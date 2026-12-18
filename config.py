"""Настройки проекта: читаем токен из файла .env."""
import os

from dotenv import load_dotenv

# Загружаем переменные из .env в окружение
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# Путь к файлу базы данных SQLite (создастся автоматически)
DB_PATH = os.getenv("DB_PATH", "tasks.db")
