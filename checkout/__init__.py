from fastapi import APIRouter
import sqlite3

router = APIRouter(prefix="/events")


# Database connection helper
def get_db():
    conn = sqlite3.connect("fest.db")
    conn.row_factory = sqlite3.Row
    return conn


@router.get("")
def get_events():
    conn = get_db()
    cursor = conn.cursor()

    # Optimized DB fetch
    rows = cursor.execute(
        "SELECT id, name, fee, category FROM events"
    ).fetchall()

    events = [
        {
            "id": row["id"],
            "name": row["name"],
            "fee": row["fee"],
            "category": row["category"]
        }
        for row in rows
    ]

    conn.close()
    return events
