from fastapi import APIRouter
from pydantic import BaseModel
from app.services import user_service

router = APIRouter()

class UserCreate(BaseModel):
    name: str
    email: str

@router.post("/")
def create_user(user: UserCreate):
    return user_service.create_user(user.name, user.email)

@router.get("/")
def get_users():
    return user_service.get_users()
