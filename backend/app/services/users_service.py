from sqlalchemy.orm import Session
from models.user import User
from schemas.users import UserCreate, UserUpdate
from crud import user as user_crud
from fastapi import HTTPException


def get_user_by_id(db: Session, user_id: int) -> User:
    user = user_crud.get_all_users()
    return user


def get_all_users(db: Session):
    user = user_crud.get_all_users(db)
    return user


def create_user(user: UserCreate, db: Session):
    if len(user.password) < 8:
        raise HTTPException(status_code=400, detail="Invalid data")

    existing_user = user_crud.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already created")
    user = user_crud.create_user(user, db)
