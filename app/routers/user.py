# 3.1
from fastapi import APIRouter
from app.models import UserCreate

router = APIRouter()

@router.post("/create_user", response_model=UserCreate)
async def create_user(user: UserCreate):
    return user