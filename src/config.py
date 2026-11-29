import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# env for pytest
BASE_DIR = Path(os.path.abspath(__file__)).parent.parent
TARGET_ENV_FILE = os.getenv("ENV_FILE", ".env")
ENV_FILE_PATH = BASE_DIR / TARGET_ENV_FILE

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str

    @property
    def DATABASE_URL_psycopg(self):
        return f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def DATABASE_URL_asyncpg(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE_PATH),
        env_file_encoding="utf-8"
    )

settings = Settings()
