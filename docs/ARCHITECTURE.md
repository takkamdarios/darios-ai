# Architecture

## Overview

DARIOS AI is a local-first AI command center for Windows. The desktop shell orchestrates Docker services, local models, voice I/O, memory search, and agent workflows.

## Stack

| Layer | Technology | Role |
| --- | --- | --- |
| Desktop UI | Tauri or Electron | Windows `.exe`, Mist Core visuals, voice UX |
| Backend API | Python FastAPI | Agents, routing, memory, tool execution |
| LLM | Ollama | Local chat and reasoning |
| STT | Whisper.cpp | Speech-to-text |
| TTS | Piper | Text-to-speech |
| Wake word | openWakeWord | "Hey Darios" activation |
| Vector memory | Chroma or pgvector | Fog Memory document search |
| App DB | PostgreSQL | Sessions, settings, metadata |
| Queue | Redis | Background jobs and agent tasks |

## System diagram

```text
┌─────────────────────────────────────────────────────────┐
│                    Windows Desktop App                   │
│  Wanderer UI · Mist Core · Skill Compass · Privacy UI   │
└──────────────────────────┬──────────────────────────────┘
                           │ HTTP / WebSocket
┌──────────────────────────▼──────────────────────────────┐
│                   FastAPI Backend                        │
│  Intent routing · Characters · Decision Lantern · Tools  │
└──────┬──────────┬──────────┬──────────┬─────────────────┘
       │          │          │          │
   Ollama    Whisper.cpp   Piper    Chroma/pgvector
       │          │          │          │
   PostgreSQL   Redis    Docker services
```

## Core concepts

### Mist Core

Central visual object that changes shape by AI state:

- **Listening** — soundwave circle
- **Searching** — scanning compass
- **Thinking** — neural constellation
- **Speaking** — pulsing orb
- **Executing** — lit railway path
- **Security warning** — red shield/lighthouse
- **Done** — clear horizon

### Fog Memory

Local documents, notes, and preferences stored as embeddings. Queries visually scan floating memory cards in the UI.

### Decision Lantern

Before important actions, the assistant summarizes:

- What it understood
- Best action
- Risk level
- Whether confirmation is required

### Risk Lighthouse

Dangerous commands trigger a security review flow before execution.

### The Council

For complex decisions, multiple characters respond with balanced perspectives.

## ML strategy

Do not train a full model from scratch. Use open-source models and build intelligence around them:

| Need | Approach |
| --- | --- |
| Chat/reasoning | Ollama local LLM |
| Voice-to-text | Whisper.cpp |
| Text-to-speech | Piper |
| Wake word | openWakeWord |
| Memory search | Embeddings + vector DB |
| Intent detection | Small classifier (later) |
| Personal style | Prompts + templates first |

## Privacy model

**Local Privacy Bubble** — when enabled:

- Internet: Off
- Data leaves PC: No
- Only local tools and models are used

Web access requires explicit user confirmation.

## MVP scope

1. Windows desktop app shell
2. Local Ollama chat
3. Voice input + TTS output
4. Visual states: listening, thinking, speaking, done
5. Local document upload and Q&A
6. Jira ticket generator
7. Docker helper
8. Security warning before risky actions

## Future phases

- Full character system (6 modes)
- Skill Compass auto-routing
- Speaker verification
- Demo mode for interviews
- Fine-tuned intent classifier
- Enterprise Jira/Confluence integrations
