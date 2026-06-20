"""Shared Pydantic models."""

from pydantic import BaseModel, Field

from app.core.state import AssistantState, Character


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    character: Character | None = None
    include_memory: bool = True
    demo_mode: bool = False


class ChatResponse(BaseModel):
    reply: str
    character: Character
    state: AssistantState
    memory_cards: list[str] = Field(default_factory=list)
    decision_lantern: dict | None = None
    risk_assessment: dict | None = None
    council: list[dict] | None = None


class SystemStatus(BaseModel):
    ollama: bool
    chroma: bool
    postgres: bool
    redis: bool
    privacy_mode: str
    model: str
    state: AssistantState
    character: Character


class DocumentInfo(BaseModel):
    id: str
    filename: str
    chunks: int
    preview: str


class SecurityCheckRequest(BaseModel):
    command: str


class SecurityCheckResponse(BaseModel):
    risky: bool
    level: str
    reasons: list[str]
    recommendation: str
