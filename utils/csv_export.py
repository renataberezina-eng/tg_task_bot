"""Превращает список задач в CSV-файл (в памяти, без записи на диск)."""
import csv
import io

from aiogram.types import BufferedInputFile


def tasks_to_csv_file(tasks: list[tuple]) -> BufferedInputFile:
    """Принимает задачи из БД и возвращает файл, готовый к отправке в Telegram."""
    buffer = io.StringIO()
    # delimiter=";" — так CSV корректно открывается в русском Excel
    writer = csv.writer(buffer, delimiter=";")
    writer.writerow(["id", "text", "user", "created_at", "Статус", "Категория"])  # заголовки
    for task in tasks:
        writer.writerow(list(task) + ["", ""])

    # utf-8-sig добавляет метку BOM, чтобы Excel правильно показал кириллицу
    data = buffer.getvalue().encode("utf-8-sig")
    return BufferedInputFile(data, filename="tasks.csv")
