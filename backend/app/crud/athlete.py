from sqlalchemy.orm import Session
from sqlalchemy import text, distinct, func, desc
from models.athlete import Athlete
from crud import athlete as athlete_crud
from fastapi import HTTPException
from typing import List
from schemas.athlete import TopAthlete, CountryCount
from sqlalchemy.dialects import postgresql


def get_top_num_of_athletes(db: Session, top_num: int) -> List[TopAthlete]:
    result = db.execute(
        text(
            "select name, count(*) as amount_of_times_competed from athlete_events group by name order by amount_of_times_competed desc limit :top_num"
        ),
        {"top_num": top_num},
    )
    rows = result.fetchall()
    return [TopAthlete(name=row[0], amount_of_times_competed=row[1]) for row in rows]


def get_athlete_profile(db: Session, name: str) -> List[Athlete]:

    athletes = (
        db.query(Athlete)
        .distinct(Athlete.name)
        .filter(Athlete.name.like(f"%{name}%"))
        .limit(10)
        .all()
    )
    return athletes


# results = (
#         db.query(Athlete.team, func.count(Athlete.team))
#         # .filter(Athlete.team.like("{letter}%"))
#         .group_by(Athlete.team).all()
#     )


def get_country_medal_records(db: Session) -> List[CountryCount]:

    results = (
        db.query(Athlete.team, func.count(Athlete.team).label("country_medal_count"))
        .distinct(Athlete.team)
        .group_by(Athlete.team)
        .all()
    )

    return results


<<<<<<< HEAD
def get_athlete_country(db: Session) -> List[CountryCount]:

    results = (
        db.query(Athlete.team, func.count(Athlete.team).label("country_medal_count"))
        .distinct(Athlete.team)
        .group_by(Athlete.team)
        .all()
    )

    return results
=======
def this_is_a_test():
    this = "this may break"

    return this
>>>>>>> 3e1801c (this is more practice)
