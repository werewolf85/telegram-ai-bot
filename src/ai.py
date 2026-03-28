import aiohttp
from typing import List, Dict, Any, Optional
from .config import Config

class AIProvider:
    async def generate(self, messages: List[Dict[str, str]]) -> str:
        raise NotImplementedError

class OpenRouterProvider(AIProvider):
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        self.url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/yourusername/telegram-ai-bot",  # опционально
            "X-Title": Config.BOT_NAME
        }

    async def generate(self, messages: List[Dict[str, str]]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": 2000,
            "temperature": 0.7
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(self.url, json=payload, headers=self.headers) as resp:
                if resp.status != 200:
                    text = await resp.text()
                    return f"Ошибка AI провайдера: {resp.status} - {text}"
                data = await resp.json()
                return data["choices"][0]["message"]["content"]

class OllamaProvider(AIProvider):
    def __init__(self, base_url: str, model: str):
        self.base_url = base_url.rstrip('/')
        self.model = model
        self.url = f"{self.base_url}/api/chat"

    async def generate(self, messages: List[Dict[str, str]]) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(self.url, json=payload) as resp:
                if resp.status != 200:
                    text = await resp.text()
                    return f"Ошибка Ollama: {resp.status} - {text}"
                data = await resp.json()
                return data["message"]["content"]

def get_ai_provider() -> AIProvider:
    """Фабрика провайдера AI в зависимости от конфига"""
    if Config.OLLAMA_BASE_URL:
        return OllamaProvider(Config.OLLAMA_BASE_URL, Config.OLLAMA_MODEL)
    else:
        return OpenRouterProvider(Config.OPENROUTER_API_KEY, Config.AI_MODEL)