"""Chat API routes."""

from fastapi import APIRouter

from app.agents.router import process_chat
from app.core.models import ChatRequest, ChatResponse

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    return await process_chat(request)


@router.post("/demo", response_model=ChatResponse)
async def demo_chat() -> ChatResponse:
    return await process_chat(ChatRequest(message="demo", demo_mode=True))
