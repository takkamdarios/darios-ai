# DARIOS AI — Backend

Python FastAPI backend for agents, memory, voice orchestration, and tool execution.

## Structure (planned)

```
backend/
├── app/
│   ├── main.py           # FastAPI entry point
│   ├── agents/           # Character agents (Architect, Strategist, etc.)
│   ├── api/              # REST + WebSocket routes
│   ├── core/             # Config, security, privacy mode
│   ├── memory/           # Fog Memory — embeddings + vector search
│   ├── services/         # Ollama, Whisper, Piper clients
│   └── tools/            # Jira generator, Docker helper, script analyzer
├── tests/
└── requirements.txt
```

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

## Environment

Copy `.env.example` to `.env` and configure:

- `OLLAMA_BASE_URL`
- `DATABASE_URL`
- `REDIS_URL`
- `CHROMA_HOST`

## Privacy

When `PRIVACY_MODE=local`, the backend must not make outbound network requests except to local Docker services.
