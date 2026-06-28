from app.core.config import get_settings


class WebSearchService:
    """
    Placeholder for external search integration.

    For the MVP, the agent can call this tool when the local catalog is not enough.
    The implementation is intentionally conservative so the project can run fully local
    by default and only uses the web when the user explicitly enables a provider.
    """

    def __init__(self) -> None:
        self.settings = get_settings()

    def search_keyboard_model(self, model_name: str) -> dict:
        if self.settings.search_provider == "disabled":
            return {
                "enabled": False,
                "model_name": model_name,
                "message": (
                    "Web search is disabled. Configure SEARCH_PROVIDER and SEARCH_API_KEY "
                    "to enable online fallback for missing keyboard models."
                ),
            }

        return {
            "enabled": True,
            "model_name": model_name,
            "provider": self.settings.search_provider,
            "message": (
                "Online search provider configured. Implement the provider-specific HTTP "
                "call in this service before production use."
            ),
            "results": [],
        }
