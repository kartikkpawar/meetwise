from fastapi import APIRouter, Depends

from api.controllers.auth_controller import sync_user
from utils.schemas import UserResponse

router = APIRouter()


@router.post("/sync", response_model=UserResponse)
async def sync_current_user(user: UserResponse = Depends(sync_user)):
    """Sync the authenticated Clerk profile into the Meetwise database."""
    return user
