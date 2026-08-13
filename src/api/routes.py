from fastapi import APIRouter

from src.api.schemas import AskRequest, AskResponse, RebuildIndexResponse
from src.rag_pipeline import ask_question, rebuild_index


router = APIRouter()


@router.post("/ask", response_model=AskResponse)
def ask(request: AskRequest) -> AskResponse:
    result = ask_question(question=request.question, top_k=request.top_k)
    return AskResponse(**result)


@router.post("/index/rebuild", response_model=RebuildIndexResponse)
def rebuild() -> RebuildIndexResponse:
    result = rebuild_index()
    return RebuildIndexResponse(**result)
