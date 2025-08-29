from fastapi import FastAPI, APIRouter, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import db.base as base
from crud import user

# from routers import users, athletes
from routers import users
from routers import athletes

# from database import get_db

app = FastAPI()

origins = ["http://localhost:5173", "localhost:5173"]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["root"])
async def read_root() -> dict:
    return {"message": "Welcome to the party!"}


app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(athletes.router, prefix="/athletes", tags=["Athletes"])
