from __future__ import annotations

import hashlib
import json
from pathlib import Path

from pypdf import PdfReader

from app.core.config import get_settings
from app.services.rag.vector_store import LocalVectorStore


class DocumentIngestionService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.vector_store = LocalVectorStore()

    def rebuild_index(self) -> dict:
        self.vector_store.reset()

        indexed_sources: list[dict] = []
        totals = {"documents": 0, "chunks": 0}

        for folder, source_type in (
            (self.settings.books_path, "book"),
            (self.settings.manuals_path, "manual"),
        ):
            folder_report = self._index_folder(folder=folder, source_type=source_type)
            indexed_sources.extend(folder_report["sources"])
            totals["documents"] += folder_report["document_count"]
            totals["chunks"] += folder_report["chunk_count"]

        manifest = {
            "embedding_model": self.settings.ollama_embedding_model,
            "vector_store_path": str(self.settings.vector_store_path),
            "documents_indexed": totals["documents"],
            "chunks_indexed": totals["chunks"],
            "sources": indexed_sources,
        }
        self._write_manifest(manifest)
        return manifest

    def _index_folder(self, folder: Path, source_type: str) -> dict:
        if not folder.exists():
            return {"sources": [], "document_count": 0, "chunk_count": 0}

        sources: list[dict] = []
        documents: list[str] = []
        metadatas: list[dict] = []
        ids: list[str] = []
        document_count = 0

        for file_path in sorted(folder.iterdir()):
            if file_path.is_dir() or file_path.suffix.lower() not in {".pdf", ".txt", ".md"}:
                continue

            raw_text = self._extract_text(file_path)
            chunks = chunk_text(raw_text)
            if not chunks:
                continue

            document_count += 1
            sources.append(
                {
                    "filename": file_path.name,
                    "source_type": source_type,
                    "chunk_count": len(chunks),
                }
            )

            for index, chunk in enumerate(chunks):
                documents.append(chunk)
                metadatas.append(
                    {
                        "source": file_path.name,
                        "source_type": source_type,
                        "chunk": index,
                    }
                )
                ids.append(self._build_chunk_id(file_path=file_path, chunk_index=index))

        if documents:
            self.vector_store.add_documents(documents=documents, metadatas=metadatas, ids=ids)

        return {
            "sources": sources,
            "document_count": document_count,
            "chunk_count": len(documents),
        }

    @staticmethod
    def _extract_text(file_path: Path) -> str:
        if file_path.suffix.lower() == ".pdf":
            reader = PdfReader(str(file_path))
            return "\n".join(page.extract_text() or "" for page in reader.pages)

        return file_path.read_text(encoding="utf-8", errors="ignore")

    @staticmethod
    def _build_chunk_id(file_path: Path, chunk_index: int) -> str:
        digest = hashlib.sha1(str(file_path).encode("utf-8")).hexdigest()[:12]
        return f"{file_path.stem}-{digest}-{chunk_index}"

    def _write_manifest(self, manifest: dict) -> None:
        processed_path = self.settings.vector_store_path.parent / "processed"
        processed_path.mkdir(parents=True, exist_ok=True)
        manifest_path = processed_path / "index_manifest.json"
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=True, indent=2), encoding="utf-8")


def chunk_text(text: str, chunk_size: int = 1200, overlap: int = 180) -> list[str]:
    normalized = " ".join(text.split())
    if not normalized:
        return []

    chunks: list[str] = []
    start = 0
    while start < len(normalized):
        end = min(len(normalized), start + chunk_size)
        chunks.append(normalized[start:end].strip())
        if end >= len(normalized):
            break
        start = max(0, end - overlap)

    return [chunk for chunk in chunks if chunk]
