from fastapi import HTTPException
from sqlalchemy.orm import Session
from repositories import user_repository

def create_user(db: Session, name: str, email: str):
    if len(name) < 3:
        raise HTTPException(status_code=400, detail="Nome muito curto")

    existing_user = user_repository.get_user_by_email(db, email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    return user_repository.create_user(db, name, email)

def list_users(db: Session):
    return user_repository.get_all_users(db)

def get_user(db: Session, user_id: int):
    user = user_repository.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return user
