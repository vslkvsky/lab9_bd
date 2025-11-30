import psycopg2
import os


def get_connection():
    return psycopg2.connect(
        dbname="university",
        user="labuser",
        password="labpass",
        host="localhost",
        port=5432
    )
