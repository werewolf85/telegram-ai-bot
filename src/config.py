import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
    AI_MODEL = os.getenv('AI_MODEL', 'openai/gpt-4o-mini')
    OLLAMA_BASE_URL = os.getenv('OLLAMA_BASE_URL')
    OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', 'llama3')
    BOT_NAME = os.getenv('BOT_NAME', 'AI Assistant')
    MAX_HISTORY = int(os.getenv('MAX_HISTORY', 50))

    # Проверка обязательных переменных
    @classmethod
    def validate(cls):
        errors = []
        if not cls.BOT_TOKEN:
            errors.append("TELEGRAM_BOT_TOKEN not set")
        if not cls.OPENROUTER_API_KEY and not cls.OLLAMA_BASE_URL:
            errors.append("Either OPENROUTER_API_KEY or OLLAMA_BASE_URL must be set")
        return errors