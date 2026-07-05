from fastapi import APIRouter

from app.schemas.api import (
    ChatRequest,
    ChatResponse,
)
from app.services.chat_service import ChatService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)

chat_service = ChatService()


@router.post(
    "",
    response_model=ChatResponse,
)
def chat(request: ChatRequest):

    result = chat_service.chat(
        session_id=request.session_id,
        message=request.message,
    )

    return ChatResponse(
        response=result.response,
        safety_category=result.safety_category,
        latency_ms=result.latency_ms
    )