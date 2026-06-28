import json
from pathlib import Path

from app.core.config import get_settings


class KeyboardCatalogService:
    def __init__(self, catalog_path: Path | None = None) -> None:
        settings = get_settings()
        self.catalog_path = catalog_path or settings.catalog_path

    def find_model(self, model_name: str) -> dict:
        catalog = self._load_catalog()
        normalized_query = model_name.strip().lower()

        exact_match = next(
            (item for item in catalog if item["model"].strip().lower() == normalized_query),
            None,
        )
        if exact_match:
            return {"found": True, "source": "local_catalog", "item": exact_match}

        similar = [
            item for item in catalog if normalized_query in item["model"].strip().lower()
        ][:5]
        return {"found": False, "source": "local_catalog", "similar_results": similar}

    def _load_catalog(self) -> list[dict]:
        if not self.catalog_path.exists():
            return []
        return json.loads(self.catalog_path.read_text(encoding="utf-8"))
