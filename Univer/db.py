import sqlite3

DB_NAME = "university.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS faculty (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        research_area TEXT
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS specialty (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        faculty_id INTEGER,
        name TEXT NOT NULL,
        education_type TEXT,
        FOREIGN KEY(faculty_id) REFERENCES faculty(id)
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS student_group (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        specialty_id INTEGER,
        course INTEGER,
        student_count INTEGER,
        FOREIGN KEY(specialty_id) REFERENCES specialty(id)
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subject (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        specialty_id INTEGER,
        name TEXT NOT NULL,
        form TEXT,
        hours INTEGER,
        type TEXT,
        teacher TEXT,
        room TEXT,
        FOREIGN KEY(specialty_id) REFERENCES specialty(id)
    )""")

    conn.commit()
    conn.close()
