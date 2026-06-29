from __future__ import annotations

import httpx

from app.core.config import get_settings


class OllamaEmbeddingService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.api_base = self.settings.ollama_api_base.rstrip("/")
        self.model = self.settings.ollama_embedding_model
        self.timeout = httpx.Timeout(60.0, connect=10.0)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []

        try:
            return self._embed_many("/api/embed", texts)
        except Exception:
            return [self._embed_single_with_legacy_api(text) for text in texts]

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]

    def _embed_many(self, endpoint: str, texts: list[str]) -> list[list[float]]:
        response = httpx.post(
            f"{self.api_base}{endpoint}",
            json={"model": self.model, "input": texts},
            timeout=self.timeout,
        )
        response.raise_for_status()
        payload = response.json()
        embeddings = payload.get("embeddings")
        if not isinstance(embeddings, list) or not embeddings:
            raise ValueError("Ollama did not return embeddings")
        return embeddings

    def _embed_single_with_legacy_api(self, text: str) -> list[float]:
        response = httpx.post(
            f"{self.api_base}/api/embeddings",
            json={"model": self.model, "prompt": text},
            timeout=self.timeout,
        )
        response.raise_for_status()
        payload = response.json()
        embedding = payload.get("embedding")
        if not isinstance(embedding, list) or not embedding:
            raise ValueError("Legacy Ollama embedding response was empty")
        return embedding
