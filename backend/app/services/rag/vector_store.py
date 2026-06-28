from pathlib import Path

import chromadb

from app.core.config import get_settings


class LocalVectorStore:
    def __init__(self, path: Path | None = None, collection_name: str = "piano_knowledge") -> None:
        settings = get_settings()
        storage_path = str(path or settings.vector_store_path)
        self.client = chromadb.PersistentClient(path=storage_path)
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def search(self, query: str, limit: int = 4) -> dict:
        if self.collection.count() == 0:
            return {"results": [], "message": "Vector store is empty. Index documents first."}

        results = self.collection.query(query_texts=[query], n_results=limit)
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        items = []
        for document, metadata, distance in zip(documents, metadatas, distances, strict=False):
            items.append(
                {
                    "document": document,
                    "metadata": metadata,
                    "distance": distance,
                }
            )

        return {"results": items}

    def add_documents(self, documents: list[str], metadatas: list[dict], ids: list[str]) -> None:
        self.collection.add(documents=documents, metadatas=metadatas, ids=ids)
