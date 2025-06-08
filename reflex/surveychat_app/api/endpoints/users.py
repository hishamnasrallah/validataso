from fastapi import APIRouter, Depends, HTTPException
from app.schemas.user import User, UserCreate
from app.services.user_service import create_user, get_user

router = APIRouter()


@router.post("/users/", response_model=User)
async def create_new_user(user: UserCreate):
    return await create_user(user)


@router.get("/users/{user_id}", response_model=User)
async def read_user(user_id: int):
    user = await get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
