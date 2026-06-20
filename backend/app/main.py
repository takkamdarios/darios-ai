"""DARIOS AI — FastAPI backend entry point."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.routes import chat, documents, system
from app.api.websocket import router as ws_router

app = FastAPI(
    title="DARIOS AI",
    description="The Wanderer Above the Sea of Data — local AI command center API",
    version="0.2.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(documents.router)
app.include_router(system.router)
app.include_router(ws_router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "message": "The mist is clear."}


@app.get("/api")
async def root() -> dict[str, str]:
    return {
        "name": "DARIOS AI",
        "tagline": "Clear the mist. Decide better. Act faster.",
    }


# Serve built frontend when available (must be last)
_frontend_dist = Path(__file__).resolve().parents[2] / "desktop" / "dist"
if _frontend_dist.exists():
    app.mount("/", StaticFiles(directory=str(_frontend_dist), html=True), name="frontend")
