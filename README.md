# Telegram-бот: общий список задач

## Запуск
1. `pip install -r requirements.txt`
2. Скопируйте `.env.example` в `.env` и вставьте токен от @BotFather
3. `python main.py`

## Структура
- `main.py` — точка входа
- `config.py` — настройки (.env)
- `database/` — работа с SQLite
- `handlers/` — обработчики команд (роутеры)
- `keyboards/` — клавиатуры
- `utils/` — вспомогательный код (экспорт в CSV)
