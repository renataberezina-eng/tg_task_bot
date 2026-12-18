"""Обработчик команды /start."""
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards.main_menu import main_menu

# Router — «папка» с обработчиками. Потом подключим её в main.py
router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        f"Привет, {message.from_user.full_name}! 👋\n\n"
        "Я бот для общего списка задач команды.\n\n"
        "Команды:\n"
        "/add <текст> — добавить задачу\n"
        "/list — показать все задачи\n"
        "/list_csv — получить задачи файлом CSV",
        reply_markup=main_menu(),
    )
