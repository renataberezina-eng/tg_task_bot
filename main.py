"""Точка входа: запускает бота. Запуск: python main.py"""
import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from database import db
from handlers import start, tasks


async def main() -> None:
    if not BOT_TOKEN:
        raise SystemExit("Не найден BOT_TOKEN. Создайте файл .env (см. .env.example)")

    logging.basicConfig(level=logging.INFO)

    db.init_db()  # создаём таблицу, если её нет

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Подключаем роутеры с обработчиками
    dp.include_router(start.router)
    dp.include_router(tasks.router)

    # Запускаем получение сообщений (long polling)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
