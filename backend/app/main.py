"""DARIOS AI — FastAPI backend entry point."""

from fastapi import FastAPI

app = FastAPI(
    title="DARIOS AI",
    description="The Wanderer Above the Sea of Data — local AI command center API",
    version="0.1.0",
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "message": "The mist is clear."}


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "name": "DARIOS AI",
        "tagline": "Clear the mist. Decide better. Act faster.",
    }
