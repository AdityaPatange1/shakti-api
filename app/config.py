from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = Field(default="Shakti API", alias="APP_NAME")
    app_env: str = Field(default="dev", alias="APP_ENV")
    app_host: str = Field(default="0.0.0.0", alias="APP_HOST")
    app_port: int = Field(default=8000, alias="APP_PORT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    mongo_uri: str = Field(default="mongodb://localhost:27017", alias="MONGO_URI")
    mongo_db_name: str = Field(default="shakti", alias="MONGO_DB_NAME")

    ollama_base_url: str = Field(default="http://localhost:11434", alias="OLLAMA_BASE_URL")
    ollama_model: str = Field(default="gemma3", alias="OLLAMA_MODEL")
    ollama_timeout_seconds: int = Field(default=45, alias="OLLAMA_TIMEOUT_SECONDS")

    admin_bootstrap_key: str = Field(default="change-me-bootstrap-admin-key", alias="ADMIN_BOOTSTRAP_KEY")
    api_key_header: str = Field(default="X-API-Key", alias="API_KEY_HEADER")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
