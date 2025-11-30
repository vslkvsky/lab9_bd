import os
import psycopg2


def get_connection():
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "postgres://labuser:labpass@localhost:5432/university"
    )

    conn = psycopg2.connect(DATABASE_URL)
    conn.autocommit = True
    return conn
