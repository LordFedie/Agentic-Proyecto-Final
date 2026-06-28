from google.adk import Agent

from app.agents.models import build_ollama_model
from app.agents.prompts import PRACTICE_COACH_PROMPT
from app.core.config import get_settings


def build_practice_coach_agent() -> Agent:
    settings = get_settings()
    return Agent(
        name="practice_coach_agent",
        model=build_ollama_model(settings.ollama_model_practice),
        description="Especialista en feedback de desempeno basado en eventos MIDI.",
        instruction=PRACTICE_COACH_PROMPT,
        tools=[],
    )
