from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from .database import Database
from .ai import get_ai_provider
from .config import Config
import logging

logger = logging.getLogger(__name__)
db = Database()
ai_provider = get_ai_provider()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await db.upsert_user(user)
    welcome = f"""Привет, {user.first_name}! Я — {Config.BOT_NAME}.

Я могу:
• Отвечать на любые вопросы
• Помогать с кодом
• Анализировать задачи

Просто напиши мне сообщение! 🚀

Команды:
/start — это сообщение
/reset — очистить историю
/stats — статистика (админ)
/help — помощь
"""
    await update.message.reply_text(welcome)

async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await db.clear_history(user.id)
    await update.message.reply_text("История диалога очищена. Начинаем с чистого листа! ✨")

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    # Только для админов (можно задать список ADMIN_IDS в .env)
    admin_ids_str = Config.ADMIN_IDS if hasattr(Config, 'ADMIN_IDS') else ""
    admin_ids = [int(i.strip()) for i in admin_ids_str.split(',') if i.strip().isdigit()]
    if user.id not in admin_ids:
        await update.message.reply_text("❌ У вас нет прав на эту команду.")
        return
    stats = await db.get_stats()
    text = f"""📊 Статистика бота:

👥 Пользователей: {stats['users']}
💬 Сообщений: {stats['messages']}
"""
    await update.message.reply_text(text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message.text

    # Сохраняем сообщение пользователя
    await db.upsert_user(user)
    await db.add_message(user.id, "user", message)

    # Показываем, что бот печатает
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    # Получаем историю
    history = await db.get_history(user.id, Config.MAX_HISTORY)
    # Форматируем для AI
    messages = [{"role": h["role"], "content": h["content"]} for h in history]

    try:
        response = await ai_provider.generate(messages)
    except Exception as e:
        logger.exception("AI generation failed")
        response = f"⚠️ Ошибка при генерации ответа: {str(e)}"

    # Сохраняем ответ бота
    await db.add_message(user.id, "assistant", response)

    # Отправляем ответ (длинные сообщения разбиваем)
    if len(response) > 4096:
        for i in range(0, len(response), 4096):
            await update.message.reply_text(response[i:i+4096])
    else:
        await update.message.reply_text(response)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = """
📚 Доступные команды:

/start — начать диалог
/reset — очистить историю
/stats — статистика (админ)
/help — эта справка

Просто напишите любой текст — я отвечу!

Используется OpenRouter AI модель.
"""
    await update.message.reply_text(help_text)