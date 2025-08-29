from fastapi import FastAPI, APIRouter, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import db.base as base
from crud import user
from services import users_service
from routers import users, athletes
from schemas import users
from typing import List

router = APIRouter()


@router.get("/getallusers", response_model=List[users.UserOut])
def get_all_users(db: Session = Depends(base.get_db)):
    return users_service.get_all_users(db)


@router.post("/createuser")
def create_user(user: users.UserCreate, db: Session = Depends(base.get_db)):
    return users_service.create_user(user, db)
