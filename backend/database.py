import sqlite3

DB = "neuro_symbolic.db"

def connect():
    return sqlite3.connect(DB)

def create_tables():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rules(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        condition TEXT,
        result TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS results(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        age INTEGER,
        glucose INTEGER,
        bp INTEGER,
        prediction TEXT
    )
    """)

    conn.commit()
    conn.close()