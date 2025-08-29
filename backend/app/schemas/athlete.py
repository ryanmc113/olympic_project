from pydantic import BaseModel


class Athlete(BaseModel):
    id: int
    name: str
    sex: str
    age: str
    height: str
    weight: str
    team: str
    noc: str
    games: str
    year: str
    season: str
    city: str
    sport: str
    event: str
    medal: str


class TopAthlete(BaseModel):
    name: str
    amount_of_times_competed: int


class CountryCount(BaseModel):
    team: str
    country_medal_count: int


class CountryCountMedalType(BaseModel):
    team: str
    country_medal_count: int
    medal_type: str
