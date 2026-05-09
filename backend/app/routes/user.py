from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.models.user import User, UserCreate
from app.services.user_service import UserService
from app.database import get_db

router = APIRouter()

@router.get("/", response_model=List[User])
async def list_users(db: Session = Depends(get_db)):
    return UserService.list_users(db)

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return UserService.create_user(db, user)

@router.get("/{user_id}", response_model=User)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    usr = UserService.get_user(db, user_id)
    if not usr:
        raise HTTPException(status_code=404, detail="User not found")
    return usr

@router.put("/{user_id}", response_model=User)
async def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    usr = UserService.update_user(db, user_id, user)
    if not usr:
        raise HTTPException(status_code=404, detail="User not found")
    return usr

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    success = UserService.delete_user(db, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return
