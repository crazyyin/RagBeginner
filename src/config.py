import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "RagBeginner")
    app_env: str = os.getenv("APP_ENV", "development")
    api_prefix: str = os.getenv("API_PREFIX", "/api/v1")

    data_dir: str = os.getenv("DATA_DIR", "data/raw")
    storage_dir: str = os.getenv("STORAGE_DIR", "storage")
    documents_path: str = os.getenv("DOCUMENTS_PATH", "storage/documents.json")
    vectors_path: str = os.getenv("VECTORS_PATH", "storage/vectors.npy")

    default_top_k: int = int(os.getenv("DEFAULT_TOP_K", "3"))
    chunk_size: int = int(os.getenv("CHUNK_SIZE", "800"))
    chunk_overlap: int = int(os.getenv("CHUNK_OVERLAP", "120"))

    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_chat_model: str = os.getenv("OPENAI_CHAT_MODEL", "gpt-4.1-mini")
    openai_embedding_model: str = os.getenv(
        "OPENAI_EMBEDDING_MODEL",
        "text-embedding-3-small",
    )


settings = Settings()
