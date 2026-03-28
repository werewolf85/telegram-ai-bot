# Telegram AI Assistant Bot

Умный бот, который отвечает на вопросы, помогает с кодом, анализирует изображения (если настроено) и сохраняет историю диалогов.

## Features

- 🤖 Общение с AI (OpenRouter API или локальная модель через Ollama)
- 📝 Поддержка Markdown, кода
- 🖼️ Анализ изображений (опционально)
- 💾 Хранение истории диалогов (SQLite)
- ⚙️ Админ-команды: статистика, управление пользователями
- 🐳 Запуск в Docker

## Быстрый старт

```bash
# 1. Клонировать/скопировать проект
cd telegram_ai_bot

# 2. Установить зависимости
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Создать .env файл
cp .env.example .env
# Отредактируй .env: укажи TELEGRAM_BOT_TOKEN и OPENROUTER_API_KEY

# 4. Запустить
python src/bot.py
```

## Docker

```bash
docker-compose up --build
```

## Команды бота

- `/start` — начать диалог
- `/reset` — очистить историю
- `/stats` — статистика (админ)
- `/help` — помощь

## Структура

```
telegram_ai_bot/
├── src/
│   ├── bot.py              # Основной файл бота
│   ├── ai.py               # Работа с AI (OpenRouter/Ollama)
│   ├── database.py         # SQLite для истории
│   ├── handlers.py         # Обработчики команд
│   └── config.py           # Конфиг из .env
├── tests/
│   └── test_bot.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env.example
└── README.md
```

## Настройка

1. **Telegram Bot Token:**  
   Напиши @BotFather в Telegram, создай бота, получи токен.

2. **OpenRouter API Key:**  
   Зарегистрируйся на https://openrouter.ai, получи API ключ.

3. **Локальная модель (опционально):**  
   Можно использовать Ollama (http://localhost:11434) вместо OpenRouter.

## Развертывание

- **Локально:** `python src/bot.py`
- **Docker:** `docker-compose up -d`
- **VPS:** Запусти через systemd или docker-compose на сервере

## Лицензия
MIT