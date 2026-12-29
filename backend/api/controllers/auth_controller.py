from fastapi import Depends, HTTPException
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from storage.database import get_db
from storage.models import User
from utils.auth import require_auth
from utils.clerk import clerk


async def sync_user(
    claims: dict = Depends(require_auth),
    db: AsyncSession = Depends(get_db)
):
    clerk_user_id = claims["sub"]

    result = await db.exec(
        select(User).where(
            User.clerk_user_id == clerk_user_id
        )
    )

    user = result.scalar_one_or_none()

    if user:
        return user

    try:
        clerk_user = await clerk.users.get_async(
            user_id=clerk_user_id
        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not fetch Clerk user profile"
        )


    email = next(
        (
            item.email_address
            for item in clerk_user.email_addresses
            if item.id == clerk_user.primary_email_address_id
        ),
        None
    )

    if not email:
        raise HTTPException(
            status_code=400,
            detail="User has no email address"
        )


    user = User(
        clerk_user_id=clerk_user.id,
        email=email,
        name=" ".join(
            filter(
                None,
                [clerk_user.first_name, clerk_user.last_name]
            )
        ),
        avatar_url=clerk_user.image_url
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)

    return user