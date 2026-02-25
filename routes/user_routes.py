from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.database import get_db
from services.user_service import create_user_service, get_all_users_service
from schemas.user_schema import UserCreate, UserResponse
from typing import List

router = APIRouter()

@router.post("/users/", response_model=UserResponse)
def create_user_route(user: UserCreate, db: Session = Depends(get_db)):
    return create_user_service(db, user)

@router.get("/users/", response_model=List[UserResponse])
def get_all_users_route(db: Session = Depends(get_db)):
    return get_all_users_service(db)
