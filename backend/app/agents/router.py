"""Main chat orchestration."""

from app.agents.prompts import COUNCIL_PROMPTS, PROMPTS
from app.core.models import ChatRequest, ChatResponse
from app.core.state import AssistantState, Character
from app.services import memory, ollama, security
from app.services.intent import COMPASS_DIRECTIONS, detect_character, needs_council
from app.services.ollama import SYSTEM_PERSONALITY
from app.tools.docker_helper import build_docker_prompt
from app.tools.jira import build_jira_prompt


def _build_decision_lantern(message: str, character: Character) -> dict:
    return {
        "understood": message[:200],
        "best_action": f"Route to {character.value} mode and respond",
        "risk": "Low",
        "need_confirmation": character == Character.ATLASSIAN and "send to jira" in message.lower(),
    }


async def process_chat(request: ChatRequest) -> ChatResponse:
    character = detect_character(request.message, request.character)
    memory_cards: list[str] = []
    context = ""
    risk = None

    if request.demo_mode:
        return ChatResponse(
            reply=(
                "Welcome to DARIOS AI.\n"
                "I am a local AI assistant built with Docker, open-source models, "
                "voice recognition, and intelligent agents.\n\n"
                "I can help with DevSecOps, Atlassian workflows, cybersecurity, "
                "teaching, coding, and personal productivity.\n\n"
                "Done. The mist is clear."
            ),
            character=Character.ASSISTANT,
            state=AssistantState.COMPLETED,
        )

    if security.message_requests_execution(request.message):
        risk = security.analyze_command(request.message)
        if risk.risky:
            return ChatResponse(
                reply=(
                    "Risk detected.\n"
                    + "\n".join(f"- {r}" for r in risk.reasons)
                    + f"\n\n{risk.recommendation}\n"
                    "Do you want a safe analysis?"
                ),
                character=Character.SECURITY,
                state=AssistantState.WARNING,
                risk_assessment=risk.model_dump(),
            )

    if request.include_memory and memory.list_documents():
        memory_cards = memory.memory_cards(request.message)
        if memory_cards:
            results = memory.search_memory(request.message, limit=3)
            context = "\n\n".join(f"[{r['title']}]: {r['snippet']}" for r in results)

    system = f"{SYSTEM_PERSONALITY}\n\n{PROMPTS[character]}"
    user_content = request.message
    if context:
        user_content = f"Context from Fog Memory:\n{context}\n\nUser: {request.message}"

    if character == Character.ATLASSIAN:
        user_content = build_jira_prompt(request.message)
    elif character == Character.ARCHITECT and "docker" in request.message.lower():
        user_content = build_docker_prompt(request.message)

    reply = await ollama.chat_completion(
        [{"role": "user", "content": user_content}],
        system=system,
    )

    council = None
    if needs_council(request.message):
        council = []
        for c, prefix in COUNCIL_PROMPTS.items():
            council.append(
                {
                    "character": c.value,
                    "direction": COMPASS_DIRECTIONS.get(c, ""),
                    "response": prefix
                    + (
                        await ollama.chat_completion(
                            [{"role": "user", "content": request.message}],
                            system=PROMPTS[c],
                        )
                    )[:400],
                }
            )

    if not reply.endswith("The mist is clear."):
        reply = reply.rstrip() + "\n\nDone. The mist is clear."

    return ChatResponse(
        reply=reply,
        character=character,
        state=AssistantState.COMPLETED,
        memory_cards=memory_cards,
        decision_lantern=_build_decision_lantern(request.message, character),
        council=council,
    )
