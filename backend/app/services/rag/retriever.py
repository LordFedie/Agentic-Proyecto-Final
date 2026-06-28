from app.services.rag.vector_store import LocalVectorStore


class PianoKnowledgeRetriever:
    def __init__(self) -> None:
        self.vector_store = LocalVectorStore()

    def search(self, query: str, limit: int = 4) -> dict:
        return self.vector_store.search(query=query, limit=limit)
