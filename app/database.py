import json
import sqlite3
from contextlib import contextmanager

from .config import DATABASE_PATH


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


@contextmanager
def db_cursor():
    connection = get_connection()
    try:
        cursor = connection.cursor()
        yield cursor
        connection.commit()
    finally:
        connection.close()


def dumps(value: object) -> str:
    return json.dumps(value, ensure_ascii=True)


def loads(value: str):
    return json.loads(value) if value else None
