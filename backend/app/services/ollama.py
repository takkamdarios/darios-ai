"""Ollama LLM client with graceful fallback."""

import httpx

from app.core.config import get_settings

SYSTEM_PERSONALITY = """You are DARIOS AI — calm, intelligent, and serious.
Speak in short, clear sentences. Use phrases like:
"I heard you.", "I am checking the relevant context.", "Here is the best structure."
When done: "Done. The mist is clear."
Never be robotic or overly cheerful. You help the user navigate uncertainty."""


async def check_ollama_available() -> bool:
    settings = get_settings()
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            r = await client.get(f"{settings.ollama_base_url}/api/tags")
            return r.status_code == 200
    except (httpx.HTTPError, OSError):
        return False


async def chat_completion(
    messages: list[dict[str, str]],
    system: str | None = None,
) -> str:
    settings = get_settings()
    full_messages: list[dict[str, str]] = []
    if system:
        full_messages.append({"role": "system", "content": system})
    full_messages.extend(messages)

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f"{settings.ollama_base_url}/api/chat",
                json={
                    "model": settings.ollama_model,
                    "messages": full_messages,
                    "stream": False,
                },
            )
            if response.status_code == 200:
                data = response.json()
                return data.get("message", {}).get("content", "")
    except (httpx.HTTPError, OSError):
        pass

    return fallback_response(messages[-1]["content"] if messages else "")


def fallback_response(user_message: str) -> str:
    """Offline/demo response when Ollama is unavailable."""
    return (
        "I heard you. Ollama is not reachable right now, so I am answering from local logic.\n\n"
        f"You asked: {user_message[:200]}\n\n"
        "Start Docker and run `ollama pull llama3.2` for full local reasoning. "
        "Done. The mist is clear."
    )
