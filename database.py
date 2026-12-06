import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "blood_donation.db"


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def create_table():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS donors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                blood_group TEXT NOT NULL,
                city TEXT NOT NULL,
                contact TEXT NOT NULL,
                consent INTEGER NOT NULL DEFAULT 0
            )
        """)


def add_donor(name, blood_group, city, contact, consent):
    with connect() as conn:
        conn.execute("""
            INSERT INTO donors
            (name, blood_group, city, contact, consent)
            VALUES (?, ?, ?, ?, ?)
        """, (
            name,
            blood_group,
            city,
            contact,
            int(consent)
        ))


def search_donors(blood_group, city):
    with connect() as conn:
        results = conn.execute("""
            SELECT name, blood_group, city, contact
            FROM donors
            WHERE blood_group = ?
            AND LOWER(city) = LOWER(?)
            AND consent = 1
        """, (blood_group, city.strip())).fetchall()

    return [dict(row) for row in results]


def get_donor_count():
    with connect() as conn:
        result = conn.execute(
            "SELECT COUNT(*) AS total FROM donors"
        ).fetchone()

    return result["total"]