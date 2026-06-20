# MVP Roadmap

## Goal

Ship a compelling Windows desktop assistant that demonstrates the DARIOS AI identity and core local-AI capabilities.

## MVP features

| # | Feature | Status |
| --- | --- | --- |
| 1 | Windows desktop app shell | Planned |
| 2 | Local Ollama chat | Planned |
| 3 | Voice command input (wake word + STT) | Planned |
| 4 | Text-to-speech answers | Planned |
| 5 | Visual states: listening, thinking, speaking, done | Planned |
| 6 | Local document upload | Planned |
| 7 | Ask questions about documents (Fog Memory) | Planned |
| 8 | Jira ticket generator | Planned |
| 9 | Docker helper | Planned |
| 10 | Security warning before risky actions | Planned |

## Phase 1 — Foundation

- [ ] Initialize Tauri/Electron desktop shell
- [ ] FastAPI backend with health endpoints
- [ ] Docker Compose: Ollama, PostgreSQL, Redis
- [ ] Basic chat UI connected to Ollama
- [ ] GitHub CI pipeline (lint + test)

## Phase 2 — Voice & visuals

- [ ] Whisper.cpp integration for STT
- [ ] Piper integration for TTS
- [ ] openWakeWord — "Hey Darios"
- [ ] Mist Core component with 4 states
- [ ] Idle, Listening, Thinking, Speaking, Done animations

## Phase 3 — Memory & characters

- [ ] Document upload pipeline
- [ ] Chroma/pgvector embedding search
- [ ] Fog Memory visual search UI
- [ ] Atlassian Strategist — Jira ticket generator
- [ ] Architect — Docker Compose helper

## Phase 4 — Trust & safety

- [ ] Decision Lantern UI
- [ ] Risk Lighthouse for script/command review
- [ ] Local Privacy Bubble indicator
- [ ] Confirmation flow for external API calls

## Phase 5 — Polish

- [ ] Demo mode for interviews
- [ ] Skill Compass routing
- [ ] Remaining characters (Code, Teacher, Executive, Security)
- [ ] The Council multi-character responses
- [ ] Windows `.exe` installer

## Success criteria

- Runs fully local with Ollama (no cloud required for core chat)
- Voice activation works reliably in a quiet room
- Document Q&A returns relevant answers from uploaded files
- Jira ticket output is structured and usable
- Risky PowerShell commands trigger warning before execution
- UI feels distinct — not a generic chatbot

## Out of scope (MVP)

- Fine-tuned custom models
- Production Jira/Confluence API integration
- Mobile apps
- Multi-user / cloud sync
- Speaker verification (post-MVP)
