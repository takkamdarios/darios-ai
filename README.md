# DARIOS AI — The Wanderer Above the Sea of Data

> **Clear the mist. Decide better. Act faster.**

DARIOS AI is a privacy-first local AI desktop assistant inspired by the idea of clearing the mist of complexity. It combines voice recognition, local open-source AI models, Docker, document memory, DevSecOps tools, Atlassian workflows, coding assistance, cybersecurity analysis, and teaching support into one intelligent Windows assistant.

**You are the Wanderer. Your work is the mist. DARIOS AI is the light that clears it.**

---

## Vision

Your assistant is not just a chatbot — it is a **local AI command center** installed on your PC, powered by Docker, open-source AI models, voice recognition, local memory, and intelligent agents.

The mist represents complexity: documents, code, meetings, Jira, Confluence, Docker, cybersecurity, emails, ideas. DARIOS AI helps you see clearly, decide, and act.

When a task completes successfully:

> **Done. The mist is clear.**

---

## Features (MVP)

| Feature | Description |
| --- | --- |
| Windows desktop app | Native `.exe` experience via Tauri or Electron |
| Local Ollama chat | Privacy-first LLM inference on your machine |
| Voice commands | Wake word + speech-to-text via Whisper.cpp |
| Text-to-speech | Natural responses via Piper |
| Visual states | Listening → Thinking → Speaking → Done |
| Document memory | Upload and query local documents (Fog Memory) |
| Jira ticket generator | Atlassian Strategist character |
| Docker helper | Architect character for DevSecOps workflows |
| Security warnings | Risk Lighthouse before dangerous actions |

---

## Architecture

```
Windows .exe (Desktop UI: Tauri / Electron)
   │
   ├── Backend: Python FastAPI
   │
   └── Docker services:
         ├── Ollama          — local LLM
         ├── Whisper.cpp     — speech-to-text
         ├── Piper           — text-to-speech
         ├── Chroma/pgvector — vector memory
         ├── PostgreSQL      — app data
         └── Redis           — task queue
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for full technical details.

---

## Characters (Skill Modes)

| Character | Purpose | Symbol |
| --- | --- | --- |
| **The Architect** | DevSecOps, Docker, APIs, CI/CD | Blue compass + mountain map |
| **The Atlassian Strategist** | Jira, Confluence, Rovo, project management | Cyan floating work cards |
| **The Security Guardian** | Cybersecurity, scripts, privacy | Red lighthouse + shield |
| **The Code Companion** | Programming and debugging | Green code particles |
| **The Teacher** | Tutoring and course creation | Warm sunrise over mist |
| **The Executive Advisor** | Meetings, career, presentations | Gold horizon line |

See [docs/CHARACTERS.md](docs/CHARACTERS.md) for personality and feature details.

---

## Quick Start

### Prerequisites

- Windows 10/11
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Git](https://git-scm.com/)
- [Node.js 20+](https://nodejs.org/) (desktop UI)
- [Python 3.11+](https://www.python.org/) (backend)

### Development setup

```powershell
# Clone the repository
git clone https://github.com/takkamdarios/darios-ai.git
cd darios-ai

# Start everything (Docker + backend + UI)
.\scripts\start-darios.ps1
```

Or run components separately:

```powershell
# Docker services (Ollama, Chroma, Postgres, Redis)
docker compose -f docker/docker-compose.yml up -d
ollama pull llama3.2

# Backend
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Desktop UI (new terminal)
cd desktop
npm install
npm run dev
# Open http://localhost:5173
```

Production build (backend serves the built UI):

```powershell
cd desktop && npm run build
cd ../backend && uvicorn app.main:app --port 8000
# Open http://localhost:8000
```

---

## Repository Structure

```
darios-ai/
├── .github/          # CI/CD, issue/PR templates, branch rules
├── backend/          # Python FastAPI API and agents
├── desktop/          # Tauri/Electron Windows UI
├── docker/           # Docker Compose and service configs
├── docs/             # Architecture, characters, visual identity
└── scripts/          # Setup and automation scripts
```

---

## Branch Strategy

| Branch | Purpose |
| --- | --- |
| `main` | Production-ready releases |
| `develop` | Integration branch for active development |
| `feature/*` | New features |
| `fix/*` | Bug fixes |
| `release/*` | Release preparation |

All changes to `main` and `develop` require pull requests with review.

---

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

---

## Security

For security concerns, see [SECURITY.md](SECURITY.md). DARIOS AI includes a **Local Privacy Bubble** — when using only local tools, no data leaves your PC.

---

## License

MIT License — see [LICENSE](LICENSE).

---

## Slogan

**DARIOS AI — Clear the mist. Decide better. Act faster.**
