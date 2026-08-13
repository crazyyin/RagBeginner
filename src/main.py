from fastapi import FastAPI

from src.api.routes import router
from src.config import settings


app = FastAPI(
    title=settings.app_name,
    description="A beginner-friendly RAG backend built with FastAPI.",
    version="0.1.0",
)

app.include_router(router, prefix=settings.api_prefix)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "app": settings.app_name,
        "env": settings.app_env,
    }
