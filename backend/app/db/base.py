# from sqlalchemy.orm import declarative_base
import psycopg2
import urllib.parse
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
import urllib.parse
from sqlalchemy import URL
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base


load_dotenv()
hash_password = urllib.parse.quote_plus(os.getenv("PASSWORD"))

url_object = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password=hash_password,  # plain (unescaped) text
    host=os.getenv("HOST"),
    database="postgres",
)


engine = create_engine(url_object)
# Base = declarative_base()

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# 5. Dependency to get DB session
def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
