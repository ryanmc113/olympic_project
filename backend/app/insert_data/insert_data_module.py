import psycopg2
from psycopg2.extras import execute_values
import os
from dotenv import load_dotenv
import csv
import time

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


def get_header_column(csv_name):
    with open(csv_name, newline="") as csvfile:
        reader = csv.reader(csvfile)

        # To skip the header (optional)
        header = next(reader)
        print(header)
        return header


def create_db_table_string(list_of_columns):
    column_strings = ""
    for num_column in range(1, len(list_of_columns)):
        if num_column == (len(list_of_columns) - 1):
            column_strings += f" {list_of_columns[num_column]} varchar"
        else:
            column_strings += f" {list_of_columns[num_column]} varchar, "

    return column_strings


def create_db_table(csv_name):
    try:
        list_of_columns = get_header_column(csv_name)
        db_table_str = create_db_table_string(list_of_columns)
        table_name = csv_name.replace(".csv", "")
        cur = conn.cursor()
        try:
            cur.execute(
                f"CREATE TABLE IF NOT EXISTS {table_name} ({list_of_columns[0]} serial PRIMARY KEY,"
                + f"{db_table_str}"
                + ");"
            )
            print("success!")
        except psycopg2.Error as e:
            print(e)
    except psycopg2.Error as e:
        print(str(e))
    finally:
        conn.commit()
        return table_name


def fetch_column_names(table_name):
    cur = conn.cursor()
    sql_column_names_qry = f"select COLUMN_NAME from information_schema.columns\
                where table_name='{table_name}'"
    new_list = []
    cur.execute(sql_column_names_qry)
    publisher_records = cur.fetchall()
    count = 0
    for tup in publisher_records:
        if count == 0:
            pass
        else:
            new_list.append(tup[0])
        count += 1
    new_tup = tuple(new_list)
    final_column_str = str(new_tup).replace("'", "")
    return final_column_str


def insert_data(csv_name):
    cur = conn.cursor()
    num_of_records = 0
    table_name = csv_name.replace(".csv", "")
    column_names = fetch_column_names(table_name)
    print(column_names)
    insert_query = (
        """
    INSERT INTO athlete_events """
        + column_names
        + """
    VALUES %s;
    SELECT count(*) FROM """
        + table_name
        + """
    """
    )
    data = data_generator_from_cvs(csv_name)

    try:
        # Executing the INSERT statement
        if len(data) < 100_000:
            execute_values(cur, insert_query, data)
        else:
            start = 0
            end = batching_len(len(data))
            while end < len(data):
                batch = data[start:end]
                execute_values(cur, insert_query, batch)
                start += 50000
                previous_end = end
                end += 50000
                if end > len(data):
                    end = len(data)
                    batch = data[previous_end:end]
                    num_of_records = execute_values(
                        cur, insert_query, batch, fetch=True
                    )
                    break
        print("Success insert!")

    except psycopg2.Error as e:
        with open("log.txt", "a") as f:
            # f.write(str(data))
            f.write(str(e))
        # print(e)
    finally:
        conn.commit()
        conn.close()
        cur.close()

    return num_of_records


def batching_len(data_len):
    if data_len > 100_000:
        incrmental_num = 50_000
    elif data_len > 1_000_000:
        incrmental_num = 500_000
    return incrmental_num


def data_generator_from_cvs(csv_name):
    data = []
    with open(csv_name, mode="r") as file:
        csv_file = csv.reader(file)
        for lines in csv_file:
            lines.pop(0)
            new_line = tuple(lines)
            data.append(new_line)

        data.pop(0)

    return data


# example usage # sample dataset
def clean_csv(csv_name, new_csv_name):
    data = {"new set"}

    with open(csv_name, mode="r") as file:
        csv_file = csv.reader(file)
        for lines in csv_file:
            new_line = tuple(lines)
            data.add(new_line)
    # for item in data:
    with open(new_csv_name, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)

    return data


table_name = "athlete_events"
csv_name = "athlete_events.csv"
new_csv_name = "clean_athlete_events.csv"
create_db_table(csv_name=csv_name)
print(insert_data(csv_name=csv_name))
