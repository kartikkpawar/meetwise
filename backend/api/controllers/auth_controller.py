from fastapi import Depends, HTTPException
from sqlmodel import Session, select

from storage.database import get_db
from storage.models import User
from utils.auth import require_auth
from utils.clerk import clerk
from utils.schemas import UserResponse


async def sync_user(
    state=Depends(require_auth),
    db: Session = Depends(get_db),
) -> UserResponse:
    """Upsert the currently authenticated Clerk user into our local DB."""
    clerk_user_id = state.payload.get("sub")
    if not clerk_user_id:
        raise HTTPException(status_code=401, detail="Missing Clerk user ID")

    try:
        clerk_user = await clerk.users.get_async(user_id=clerk_user_id)
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail="Could not fetch Clerk user profile from Clerk",
        ) from exc

    primary_email_id = clerk_user.primary_email_address_id
    email = next(
        (
            address.email_address
            for address in (clerk_user.email_addresses or [])
            if address.id == primary_email_id
        ),
        None,
    )
    if not email:
        raise HTTPException(status_code=400, detail="Clerk user has no primary email")

    full_name = " ".join(
        part for part in (clerk_user.first_name, clerk_user.last_name) if part
    ) or None

    user = db.exec(
        select(User).where(User.clerk_user_id == clerk_user_id)
    ).first()

    if user is None:
        user = User(
            clerk_user_id=clerk_user_id,
            email=email,
            name=full_name,
            avatar_url=clerk_user.image_url,
        )
        db.add(user)
    else:
        # Keep the local profile current when a user changes details in Clerk.
        user.email = email
        user.name = full_name
        user.avatar_url = clerk_user.image_url

    try:
        db.commit()
        db.refresh(user)
    except Exception as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to save user profile") from exc

    return UserResponse.model_validate(user)
