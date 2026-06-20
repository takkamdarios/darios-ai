"""WebSocket for real-time assistant state."""

import asyncio
import json

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.core.state import STATE_MESSAGES, AssistantState

router = APIRouter()

_connections: set[WebSocket] = set()
_current_state = AssistantState.IDLE
_state_message = STATE_MESSAGES[AssistantState.IDLE]


async def broadcast_state(
    state: AssistantState,
    message: str | None = None,
    extra: dict | None = None,
):
    global _current_state, _state_message
    _current_state = state
    _state_message = message or STATE_MESSAGES.get(state, "")
    payload = {"state": state.value, "message": _state_message, **(extra or {})}
    dead: list[WebSocket] = []
    for ws in _connections:
        try:
            await ws.send_json(payload)
        except Exception:
            dead.append(ws)
    for ws in dead:
        _connections.discard(ws)


@router.websocket("/ws/state")
async def state_websocket(websocket: WebSocket):
    await websocket.accept()
    _connections.add(websocket)
    await websocket.send_json(
        {"state": _current_state.value, "message": _state_message}
    )
    try:
        while True:
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
                state_name = msg.get("state", "idle")
                state = AssistantState(state_name)
                await broadcast_state(state, msg.get("message"))
            except (ValueError, KeyError):
                await websocket.send_json({"error": "Invalid state payload"})
    except WebSocketDisconnect:
        _connections.discard(websocket)


async def animate_chat_states():
    """Drive visual state sequence for chat processing."""
    sequence = [
        (AssistantState.HEARD, "I heard you.", 0.4),
        (AssistantState.UNDERSTANDING, None, 0.5),
        (AssistantState.SEARCHING, "Searching your knowledge...", 0.6),
        (AssistantState.THINKING, None, 0.8),
        (AssistantState.SPEAKING, "Answering...", 0.3),
    ]
    for state, message, delay in sequence:
        await broadcast_state(state, message)
        await asyncio.sleep(delay)
