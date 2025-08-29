from sqlalchemy.orm import Session
from models.user import User
from schemas.athlete import Athlete
from crud import athlete as athlete_crud
from fastapi import HTTPException
from typing import List


def get_top_num_of_athletes(db: Session, top_num: int) -> List[Athlete]:
    athletes = athlete_crud.get_top_num_of_athletes(db, top_num)
    return athletes


def get_athlete_profile(db: Session, name: str) -> List[Athlete]:
    athletes = athlete_crud.get_athlete_profile(db, name)
    return athletes


def get_country_medal_records(db: Session):
    athletes = athlete_crud.get_country_medal_records(db)
    return athletes
