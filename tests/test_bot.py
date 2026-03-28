import pytest
from src.ai import OpenRouterProvider, OllamaProvider
from src.database import Database

@pytest.mark.asyncio
async def test_openrouter_provider():
    # Тест требует реального API ключа, поэтому пропускаем или используем mock
    pass

def test_database_init():
    db = Database(":memory:")
    # Здесь можно тестировать методы БД
    assert db.db_path == ":memory:"