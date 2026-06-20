"""Application configuration."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2"
    database_url: str = "postgresql://darios:darios@localhost:5432/darios"
    redis_url: str = "redis://localhost:6379/0"
    chroma_host: str = "localhost"
    chroma_port: int = 8001
    privacy_mode: str = "local"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    upload_dir: Path = Path("uploads")
    memory_dir: Path = Path("memory")

    @property
    def is_local_privacy(self) -> bool:
        return self.privacy_mode.lower() == "local"


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    settings.memory_dir.mkdir(parents=True, exist_ok=True)
    return settings
