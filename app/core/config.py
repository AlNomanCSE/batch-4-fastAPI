from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore")
    app_name: str = "CRM API"
    database_url: str = f"sqlite:///{BASE_DIR/'db.sqlite3'}"


settings = Settings()
