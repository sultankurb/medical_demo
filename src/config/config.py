from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


class AppsConfig(BaseSettings):
    DB_URL: str = "sqlite+aiosqlite:///db.sqlite3"
    model_config = SettingsConfigDict(
        env_file=f"{BASE_DIR}/.env"
    )
    BASE_URL: str = "http://localhost:8000"


def get_settings() -> AppsConfig:
    return AppsConfig()

settings = get_settings()