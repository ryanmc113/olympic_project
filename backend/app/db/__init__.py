"""Create SQLAlchemy engine and session objects."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base
import psycopg2
import urllib.parse
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
import urllib.parse
from sqlalchemy import URL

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


# Create database session
Session = sessionmaker(bind=engine)
session = Session()
