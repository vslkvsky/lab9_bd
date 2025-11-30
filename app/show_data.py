from db import get_connection
from tabulate import tabulate

conn = get_connection()
cur = conn.cursor()


def show_table(name):
    cur.execute(f"SELECT * FROM {name};")
    rows = cur.fetchall()
    colnames = [desc[0] for desc in cur.description]
    print(f"\n=== {name.upper()} ===")
    print(tabulate(rows, headers=colnames, tablefmt="psql"))


show_table("students")
show_table("subjects")
show_table("exams")

conn.close()
