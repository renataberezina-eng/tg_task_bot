"""Работа с базой данных SQLite.

Используем стандартный модуль sqlite3. Он синхронный, но запросы здесь
очень быстрые, поэтому для простого бота этого достаточно.
"""
import sqlite3
from datetime import datetime

from config import DB_PATH


def _connect() -> sqlite3.Connection:
    """Открывает соединение с базой."""
    return sqlite3.connect(DB_PATH)


def init_db() -> None:
    """Создаёт таблицу tasks, если её ещё нет."""
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                text       TEXT NOT NULL,
                user       TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


def add_task(text: str, user: str) -> int:
    """Добавляет задачу и возвращает её id."""
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with _connect() as conn:
        cursor = conn.execute(
            "INSERT INTO tasks (text, user, created_at) VALUES (?, ?, ?)",
            (text, user, created_at),
        )
        return cursor.lastrowid


def get_all_tasks() -> list[tuple]:
    """Возвращает все задачи: список кортежей (id, text, user, created_at)."""
    with _connect() as conn:
        cursor = conn.execute(
            "SELECT id, text, user, created_at FROM tasks ORDER BY id"
        )
        return cursor.fetchall()
