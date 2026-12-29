from fastapi import APIRouter, Depends
from api.controllers.auth_controller import sync_user

router = APIRouter()


@router.post("/sync")
async def sync(
    result=Depends(sync_user)
):
    return result