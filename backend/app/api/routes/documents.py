"""Document upload and Fog Memory routes."""

from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.core.models import DocumentInfo
from app.services import memory

router = APIRouter(prefix="/api/documents", tags=["documents"])

TEXT_EXTENSIONS = {
    ".txt", ".md", ".json", ".csv", ".py", ".js", ".ts", ".yaml", ".yml", ".html", ".css",
}


@router.get("", response_model=list[DocumentInfo])
async def list_docs() -> list[DocumentInfo]:
    return [DocumentInfo(**d) for d in memory.list_documents()]


@router.post("/upload", response_model=DocumentInfo)
async def upload_document(file: UploadFile = File(...)) -> DocumentInfo:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename required")

    suffix = Path(file.filename).suffix.lower()
    if suffix not in TEXT_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Supported types: {', '.join(sorted(TEXT_EXTENSIONS))}",
        )

    content = (await file.read()).decode("utf-8", errors="replace")
    if not content.strip():
        raise HTTPException(status_code=400, detail="Empty file")

    result = memory.ingest_document(file.filename, content)
    return DocumentInfo(**result)
