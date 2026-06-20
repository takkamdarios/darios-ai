"""Assistant visual and session state."""

from enum import StrEnum


class AssistantState(StrEnum):
    IDLE = "idle"
    LISTENING = "listening"
    HEARD = "heard"
    UNDERSTANDING = "understanding"
    SEARCHING = "searching"
    THINKING = "thinking"
    SPEAKING = "speaking"
    EXECUTING = "executing"
    WARNING = "warning"
    COMPLETED = "completed"


class Character(StrEnum):
    ASSISTANT = "assistant"
    ARCHITECT = "architect"
    ATLASSIAN = "atlassian"
    SECURITY = "security"
    CODE = "code"
    TEACHER = "teacher"
    EXECUTIVE = "executive"


STATE_MESSAGES: dict[AssistantState, str] = {
    AssistantState.IDLE: "Standing above the mist.",
    AssistantState.LISTENING: "Listening...",
    AssistantState.HEARD: "I heard you.",
    AssistantState.UNDERSTANDING: "Interpreting your request...",
    AssistantState.SEARCHING: "Searching your knowledge...",
    AssistantState.THINKING: "Choosing the best approach...",
    AssistantState.SPEAKING: "Answering...",
    AssistantState.EXECUTING: "Performing action...",
    AssistantState.WARNING: "This action may be risky.",
    AssistantState.COMPLETED: "Done. The mist is clear.",
}


CHARACTER_LABELS: dict[Character, str] = {
    Character.ASSISTANT: "Personal Assistant",
    Character.ARCHITECT: "The Architect",
    Character.ATLASSIAN: "Atlassian Strategist",
    Character.SECURITY: "Security Guardian",
    Character.CODE: "Code Companion",
    Character.TEACHER: "The Teacher",
    Character.EXECUTIVE: "Executive Advisor",
}
