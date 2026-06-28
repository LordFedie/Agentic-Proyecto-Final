from google.adk.models.lite_llm import LiteLlm

from app.core.config import get_settings


def build_ollama_model(model_name: str) -> LiteLlm:
    settings = get_settings()
    return LiteLlm(
        model=f"{settings.ollama_provider}/{model_name}",
        api_base=settings.ollama_api_base,
    )
