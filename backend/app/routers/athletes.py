from fastapi import FastAPI, APIRouter, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import db.base as base
from routers import users, athletes
from services import athletes_service
from typing import List
from schemas import athlete


router = APIRouter()


@router.get("/topathletes/{number_of_athletes}", tags=["statistics"])
async def get_top_num_of_athletes(
    number_of_athletes: int, db: Session = Depends(base.get_db)
) -> List[athlete.TopAthlete]:
    return athletes_service.get_top_num_of_athletes(db, number_of_athletes)


@router.get("/autocomplete", tags=["athlete"])
async def get_athlete_name(
    name: str, db: Session = Depends(base.get_db)
) -> List[athlete.Athlete]:
    return athletes_service.get_athlete_profile(db, name)


@router.get("/countrymedalcount", tags=["athlete"])
async def get_country_medal_records_count(
    db: Session = Depends(base.get_db),
) -> List[athlete.CountryCount]:
    return athletes_service.get_country_medal_records(db)


# @router.get("/countrydmedalcounttype", tags=["athlete"])
# async def get_country_medal_count_type_records(
#     med
# )
