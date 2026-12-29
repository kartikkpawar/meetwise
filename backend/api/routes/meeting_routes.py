from fastapi import APIRouter
from api.controllers import meeting_controller

router = APIRouter()

@router.post("/")
def create_meeting():
    return meeting_controller.create_meeting()
