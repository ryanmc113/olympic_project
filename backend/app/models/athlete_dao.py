import psycopg2
from psycopg2.extras import execute_values
import os
from dotenv import load_dotenv

load_dotenv()
try:
    # Establish a connection
    conn = psycopg2.connect(
        host=os.getenv("HOST"),
        dbname="postgres",
        user="postgres",
        password=os.getenv("PASSWORD"),
    )
except psycopg2.Error as e:
    print(e)
    print("Connection fail")


def get_top_atheltes(number_of_athletes):
    try:
        # Establish a connection
        conn = psycopg2.connect(
            host=os.getenv("HOST"),
            dbname="postgres",
            user="postgres",
            password=os.getenv("PASSWORD"),
        )
    except psycopg2.Error as e:
        print(e)
        print("Connection fail")
    count = 30
    if number_of_athletes < 6:
        count = 30
    athlete_results = conn.execute_values(
        "select name, count(name) from athlete_events group by name having count(*) > %s",
        (count),
    )
    # while number_of_athletes > count:
    #     athlete_results = conn.execute(
    #         "select name, count(name) from athlete_events group by name having count(*) > %s",
    #         (count),
    #     )

    return athlete_results
