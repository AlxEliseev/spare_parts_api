import os
from pathlib import Path
from pydantic import SecretStr, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(os.path.abspath(__file__)).parent
TARGET_ENV_FILE = os.getenv("ENV_FILE", ".env")
ENV_FILE_PATH = BASE_DIR / TARGET_ENV_FILE



class Settings(BaseSettings):
    BOT_TOKEN: SecretStr
    API_URL: HttpUrl = "http://127.0.0.1:8080"
    
    model_config = SettingsConfigDict(
        env_file=ENV_FILE_PATH,
        env_file_encoding="utf-8"
    )

class APIEndpoints(BaseSettings):
    ITEMS: str = "/api/items"
    ITEMS_SEARCH: str = "/api/items/search"

bot_settings = Settings()
api_endpoints = APIEndpoints()