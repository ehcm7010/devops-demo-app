import os
import psycopg2
from psycopg2 import errors

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://demo:demo@localhost:5432/demo"
)

def get_conn():
    return psycopg2.connect(DATABASE_URL)

def init_db():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS items (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL
                );
            """)
        conn.commit()

def run_with_schema(operation):
    """Ejecuta operation(); si falta la tabla, la crea y reintenta una vez."""
    try:
        return operation()
    except errors.UndefinedTable:
        init_db()
        return operation()
