import asyncio
import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from .config import Config
from .handlers import start, reset, stats, handle_message, help_command
from .database import Database

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def post_init(application: Application):
    """Действия после инициализации"""
    db = Database()
    await db.init()
    logger.info("Database initialized")

async def main():
    # Проверка конфига
    errors = Config.validate()
    if errors:
        for err in errors:
            logger.error(err)
        return

    # Создание приложения
    application = Application.builder().token(Config.BOT_TOKEN).post_init(post_init).build()

    # Регистрация хендлеров
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("reset", reset))
    application.add_handler(CommandHandler("stats", stats))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Запуск бота
    logger.info(f"Bot {Config.BOT_NAME} starting...")
    await application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    asyncio.run(main())