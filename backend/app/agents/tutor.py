from google.adk import Agent

from app.agents.models import build_ollama_model
from app.agents.prompts import TUTOR_PROMPT
from app.agents.tools import retrieve_piano_knowledge
from app.core.config import get_settings


def build_tutor_agent() -> Agent:
    settings = get_settings()
    return Agent(
        name="tutor_agent",
        model=build_ollama_model(settings.ollama_model_tutor),
        description="Especialista pedagogico en piano y teclado.",
        instruction=TUTOR_PROMPT,
        tools=[retrieve_piano_knowledge],
    )
