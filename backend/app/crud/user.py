from sqlalchemy.orm import Session
from models.user import User
import schemas.users as users_sch

# from schemas import UserCreate, UserUpdate
from typing import List, Optional


def get_all_users(db: Session) -> List[User]:
    return db.query(User).all()


def get_user(db: Session, user_id: int) -> User:
    return db.query(User).get(user_id)


def get_user_by_email(db: Session, user_email: str) -> User:
    return db.query(User).filter(User.email == user_email).first()


def create_user(user: users_sch.UserCreate, db: Session) -> User:
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return users_sch.UserOut.model_validate(db_user)
