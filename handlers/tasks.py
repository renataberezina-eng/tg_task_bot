"""Обработчики задач: /add, /list, /list_csv."""
from aiogram import F, Router
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

from database import db
from keyboards.main_menu import BTN_CSV, BTN_LIST
from utils.csv_export import tasks_to_csv_file

router = Router()

# В одном сообщении Telegram помещается до 4096 символов,
# поэтому в чате показываем только последние задачи (полный список — в CSV).
MAX_TASKS_IN_CHAT = 50


@router.message(Command("add"))
async def cmd_add(message: Message, command: CommandObject) -> None:
    # command.args — всё, что написано после "/add "
    text = (command.args or "").strip()
    if not text:
        await message.answer("Напишите задачу после команды.\nПример: /add Купить кофе")
        return

    # Имя автора: @username, а если его нет — полное имя
    user = message.from_user.username
    user = f"@{user}" if user else message.from_user.full_name

    task_id = db.add_task(text, user)
    await message.answer(f"✅ Задача #{task_id} добавлена.")


# Этот обработчик срабатывает и на команду /list, и на нажатие кнопки
@router.message(Command("list"))
@router.message(F.text == BTN_LIST)
async def cmd_list(message: Message) -> None:
    tasks = db.get_all_tasks()
    if not tasks:
        await message.answer("Список пуст. Добавьте задачу: /add <текст>")
        return

    shown = tasks[-MAX_TASKS_IN_CHAT:]  # последние N задач
    lines = [f"#{t[0]} {t[1]} — {t[2]} ({t[3]})" for t in shown]
    answer = "📋 Задачи:\n\n" + "\n".join(lines)
    if len(tasks) > len(shown):
        answer += f"\n\n…показаны последние {len(shown)} из {len(tasks)}. Все — в /list_csv"
    await message.answer(answer)


@router.message(Command("list_csv"))
@router.message(F.text == BTN_CSV)
async def cmd_list_csv(message: Message) -> None:
    tasks = db.get_all_tasks()
    if not tasks:
        await message.answer("Список пуст — нечего выгружать.")
        return

    await message.answer_document(
        tasks_to_csv_file(tasks),
        caption=f"Всего задач: {len(tasks)}",
    )
