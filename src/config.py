import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_str(name: str, default: str) -> str:
    return os.getenv(name, default)


def get_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return int(value)


def get_float(name: str, default: float) -> float:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return float(value)


def get_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return value.lower() in {"1", "true", "yes", "y", "on"}


def get_path(name: str, default: str) -> Path:
    value = os.getenv(name, default)
    path = Path(value)
    if path.is_absolute():
        return path
    return BASE_DIR / path


@dataclass(frozen=True)
class Settings:
    app_name: str = get_str("APP_NAME", "RagBeginner")
    app_env: str = get_str("APP_ENV", "development")
    debug: bool = get_bool("DEBUG", True)
    api_prefix: str = get_str("API_PREFIX", "/api/v1")

    data_dir: Path = get_path("DATA_DIR", "data/raw")
    processed_dir: Path = get_path("PROCESSED_DIR", "data/processed")
    storage_dir: Path = get_path("STORAGE_DIR", "storage")
    documents_path: Path = get_path("DOCUMENTS_PATH", "storage/documents.json")
    vectors_path: Path = get_path("VECTORS_PATH", "storage/vectors.npy")

    default_top_k: int = get_int("DEFAULT_TOP_K", 3)
    chunk_size: int = get_int("CHUNK_SIZE", 800)
    chunk_overlap: int = get_int("CHUNK_OVERLAP", 120)
    similarity_threshold: float = get_float("SIMILARITY_THRESHOLD", 0.0)

    openai_api_key: str = get_str("OPENAI_API_KEY", "")
    openai_base_url: str = get_str("OPENAI_BASE_URL", "")
    openai_chat_model: str = get_str("OPENAI_CHAT_MODEL", "gpt-4.1-mini")
    openai_embedding_model: str = get_str(
        "OPENAI_EMBEDDING_MODEL",
        "text-embedding-3-small",
    )
    llm_provider: str = get_str("LLM_PROVIDER", "openai")
    llm_temperature: float = get_float("LLM_TEMPERATURE", 0.2)
    llm_max_tokens: int = get_int("LLM_MAX_TOKENS", 1000)
    llm_timeout_seconds: float = get_float("LLM_TIMEOUT_SECONDS", 60.0)


settings = Settings()
