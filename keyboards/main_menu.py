"""Клавиатуры бота."""
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

# Тексты кнопок вынесены в константы, чтобы использовать их и здесь,
# и в обработчиках (так не будет опечаток).
BTN_LIST = "📋 Список задач"
BTN_CSV = "📄 Скачать CSV"


def main_menu() -> ReplyKeyboardMarkup:
    """Клавиатура с кнопками под полем ввода."""
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=BTN_LIST), KeyboardButton(text=BTN_CSV)]],
        resize_keyboard=True,  # делаем кнопки компактными
    )
