"""Fog Memory — local document storage and search."""

import hashlib
import json
import re
from pathlib import Path

from app.core.config import get_settings

_chroma_client = None
_chroma_available = False


def _get_chroma():
    global _chroma_client, _chroma_available
    if _chroma_client is not None:
        return _chroma_client if _chroma_available else None
    try:
        import chromadb

        settings = get_settings()
        _chroma_client = chromadb.HttpClient(
            host=settings.chroma_host,
            port=settings.chroma_port,
        )
        _chroma_client.heartbeat()
        _chroma_available = True
        return _chroma_client
    except Exception:
        _chroma_available = False
        return None


def _collection():
    client = _get_chroma()
    if client:
        return client.get_or_create_collection("fog_memory")
    return None


def _chunk_text(text: str, size: int = 500) -> list[str]:
    words = text.split()
    chunks: list[str] = []
    current: list[str] = []
    length = 0
    for word in words:
        if length + len(word) > size and current:
            chunks.append(" ".join(current))
            current = [word]
            length = len(word)
        else:
            current.append(word)
            length += len(word) + 1
    if current:
        chunks.append(" ".join(current))
    return chunks or [text[:size]]


def _index_path() -> Path:
    return get_settings().memory_dir / "index.json"


def _load_local_index() -> list[dict]:
    path = _index_path()
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return []


def _save_local_index(docs: list[dict]) -> None:
    _index_path().write_text(json.dumps(docs, indent=2), encoding="utf-8")


async def check_chroma_available() -> bool:
    return _get_chroma() is not None


def ingest_document(filename: str, content: str) -> dict:
    doc_id = hashlib.sha256(f"{filename}:{content[:64]}".encode()).hexdigest()[:16]
    chunks = _chunk_text(content)
    settings = get_settings()
    file_path = settings.upload_dir / f"{doc_id}_{filename}"
    file_path.write_text(content, encoding="utf-8")

    collection = _collection()
    if collection:
        ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
        metadatas = [
            {"filename": filename, "doc_id": doc_id, "chunk": i}
            for i in range(len(chunks))
        ]
        collection.upsert(ids=ids, documents=chunks, metadatas=metadatas)

    index = _load_local_index()
    index = [d for d in index if d["id"] != doc_id]
    index.append(
        {
            "id": doc_id,
            "filename": filename,
            "chunks": len(chunks),
            "preview": content[:200].replace("\n", " "),
            "text": content,
        }
    )
    _save_local_index(index)
    preview = index[-1]["preview"]
    return {"id": doc_id, "filename": filename, "chunks": len(chunks), "preview": preview}


def list_documents() -> list[dict]:
    return [
        {"id": d["id"], "filename": d["filename"], "chunks": d["chunks"], "preview": d["preview"]}
        for d in _load_local_index()
    ]


def search_memory(query: str, limit: int = 5) -> list[dict]:
    collection = _collection()
    if collection:
        try:
            results = collection.query(query_texts=[query], n_results=limit)
            docs = results.get("documents", [[]])[0]
            metas = results.get("metadatas", [[]])[0]
            return [
                {"title": m.get("filename", "Document"), "snippet": d[:300]}
                for d, m in zip(docs, metas, strict=False)
            ]
        except Exception:
            pass

    # Keyword fallback
    query_words = set(re.findall(r"\w+", query.lower()))
    scored: list[tuple[int, dict]] = []
    for doc in _load_local_index():
        text = doc.get("text", "").lower()
        score = sum(1 for w in query_words if w in text)
        if score > 0:
            scored.append((score, {"title": doc["filename"], "snippet": doc["preview"]}))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored[:limit]]


def memory_cards(query: str) -> list[str]:
    return [r["title"] for r in search_memory(query, limit=5)]
