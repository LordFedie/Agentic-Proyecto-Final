from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="Piano Mentor AI", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    app_host: str = Field(default="127.0.0.1", alias="APP_HOST")
    app_port: int = Field(default=8000, alias="APP_PORT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    cors_origins: str = Field(default="http://localhost:5173,http://127.0.0.1:5173", alias="CORS_ORIGINS")
    chat_runtime: str = Field(default="local", alias="CHAT_RUNTIME")

    ollama_api_base: str = Field(default="http://localhost:11434", alias="OLLAMA_API_BASE")
    ollama_provider: str = Field(default="ollama_chat", alias="OLLAMA_PROVIDER")
    ollama_model_orchestrator: str = Field(default="piano-qwen3-4b", alias="OLLAMA_MODEL_ORCHESTRATOR")
    ollama_model_tutor: str = Field(default="piano-qwen3-8b", alias="OLLAMA_MODEL_TUTOR")
    ollama_model_keyboard: str = Field(default="piano-qwen3-4b", alias="OLLAMA_MODEL_KEYBOARD")
    ollama_model_practice: str = Field(default="piano-phi4-mini", alias="OLLAMA_MODEL_PRACTICE")
    ollama_embedding_model: str = Field(default="bge-m3", alias="OLLAMA_EMBEDDING_MODEL")

    vector_store_path: Path = Field(default=Path("data/vectorstore"), alias="VECTOR_STORE_PATH")
    catalog_path: Path = Field(default=Path("data/seed/keyboards/catalog.json"), alias="CATALOG_PATH")
    songs_path: Path = Field(default=Path("data/songs"), alias="SONGS_PATH")
    books_path: Path = Field(default=Path("data/documents/books"), alias="BOOKS_PATH")
    manuals_path: Path = Field(default=Path("data/documents/manuals"), alias="MANUALS_PATH")
    sqlite_path: Path = Field(default=Path("storage/app.db"), alias="SQLITE_PATH")

    search_provider: str = Field(default="disabled", alias="SEARCH_PROVIDER")
    search_api_key: str | None = Field(default=None, alias="SEARCH_API_KEY")
    search_max_results: int = Field(default=5, alias="SEARCH_MAX_RESULTS")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        populate_by_name=True,
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
