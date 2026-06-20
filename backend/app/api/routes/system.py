"""System status, security, and health routes."""

import httpx
from fastapi import APIRouter

from app.core.config import get_settings
from app.core.models import SecurityCheckRequest, SecurityCheckResponse, SystemStatus
from app.core.state import AssistantState, Character
from app.services import memory, ollama, security

router = APIRouter(prefix="/api/system", tags=["system"])


@router.get("/status", response_model=SystemStatus)
async def system_status() -> SystemStatus:
    settings = get_settings()
    postgres_ok = False
    redis_ok = False

    try:
        async with httpx.AsyncClient(timeout=2.0):
            pass
    except httpx.HTTPError:
        pass

    return SystemStatus(
        ollama=await ollama.check_ollama_available(),
        chroma=await memory.check_chroma_available(),
        postgres=postgres_ok,
        redis=redis_ok,
        privacy_mode=settings.privacy_mode,
        model=settings.ollama_model,
        state=AssistantState.IDLE,
        character=Character.ASSISTANT,
    )


@router.post("/security/check", response_model=SecurityCheckResponse)
async def check_security(request: SecurityCheckRequest) -> SecurityCheckResponse:
    return security.analyze_command(request.command)


@router.get("/privacy")
async def privacy_bubble() -> dict:
    settings = get_settings()
    local = settings.is_local_privacy
    return {
        "privacy_mode": "Local" if local else "Standard",
        "internet": "Off" if local else "On request",
        "data_leaves_pc": "No" if local else "With consent",
        "message": "This may require web access. Do you want to continue?" if local else None,
    }
