from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.sql import func
from db.base import engine

# from db.base import Base
from sqlalchemy.orm import declarative_base


Base = declarative_base()


class Athlete(Base):
    __tablename__ = "athlete_events"
    id = Column(Integer, primary_key=True, index=True, autoincrement="auto")
    name = Column(String(255))
    sex = Column(String(255))
    age = Column(String(255))
    height = Column(String(255))
    weight = Column(String(255))
    team = Column(String(255))
    noc = Column(String(255))
    games = Column(String(255))
    year = Column(String(255))
    season = Column(String(255))
    city = Column(String(255))
    sport = Column(String(255))
    event = Column(String(255))
    medal = Column(String(255))


Base.metadata.create_all(engine)
