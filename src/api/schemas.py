from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, description="User question.")
    top_k: int | None = Field(
        default=None,
        ge=1,
        le=20,
        description="Number of retrieved chunks to use.",
    )


class Source(BaseModel):
    source: str
    chunk_index: int | None = None
    score: float | None = None
    text: str | None = None


class AskResponse(BaseModel):
    answer: str
    sources: list[Source] = []


class RebuildIndexResponse(BaseModel):
    status: str
    message: str
