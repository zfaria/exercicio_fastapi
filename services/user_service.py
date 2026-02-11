from sqlalchemy.orm import Session
from repositories.user_repository import create_user, get_user_by_email, get_all_users
from schemas.user_schema import UserCreate
from fastapi import HTTPException


def create_user_service(db: Session, user: UserCreate):
    
    existing_user = get_user_by_email(db, user.email)

    if existing_user:
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    return create_user(db, user.name, user.email, user.password)


def get_all_users_service(db: Session):
    return get_all_users(db)

def get_user_by_email_service(db: Session, email: str):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    return user