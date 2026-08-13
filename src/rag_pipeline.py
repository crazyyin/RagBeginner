from src.config import settings


def ask_question(question: str, top_k: int | None = None) -> dict:
    resolved_top_k = top_k or settings.default_top_k

    return {
        "answer": (
            "RAG pipeline is not implemented yet. "
            f"Received question: {question!r}, top_k={resolved_top_k}."
        ),
        "sources": [],
    }


def rebuild_index() -> dict[str, str]:
    return {
        "status": "pending",
        "message": "Index rebuild is not implemented yet.",
    }
