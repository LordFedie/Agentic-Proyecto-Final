from pathlib import Path

from pypdf import PdfReader

from app.core.config import get_settings
from app.services.rag.vector_store import LocalVectorStore


def extract_text(pdf_path: Path) -> str:
    reader = PdfReader(str(pdf_path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 150) -> list[str]:
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        chunks.append(text[start:end].strip())
        start = max(end - overlap, end)
    return [chunk for chunk in chunks if chunk]


def index_folder(folder: Path, source_type: str) -> None:
    vector_store = LocalVectorStore()
    documents: list[str] = []
    metadatas: list[dict] = []
    ids: list[str] = []

    for pdf_path in sorted(folder.glob("*.pdf")):
        raw_text = extract_text(pdf_path)
        for index, chunk in enumerate(chunk_text(raw_text)):
            documents.append(chunk)
            metadatas.append({"source": pdf_path.name, "source_type": source_type, "chunk": index})
            ids.append(f"{pdf_path.stem}-{index}")

    if documents:
        vector_store.add_documents(documents=documents, metadatas=metadatas, ids=ids)


if __name__ == "__main__":
    settings = get_settings()
    index_folder(settings.books_path, "book")
    index_folder(settings.manuals_path, "manual")
    print("Indexing complete.")
