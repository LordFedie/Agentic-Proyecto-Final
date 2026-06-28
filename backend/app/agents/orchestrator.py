from google.adk import Agent

from app.agents.keyboard_expert import build_keyboard_expert_agent
from app.agents.models import build_ollama_model
from app.agents.practice_coach import build_practice_coach_agent
from app.agents.prompts import ORCHESTRATOR_PROMPT
from app.agents.tools import list_available_songs
from app.agents.tutor import build_tutor_agent
from app.core.config import get_settings


def build_root_agent() -> Agent:
    settings = get_settings()
    return Agent(
        name="piano_mentor_orchestrator",
        model=build_ollama_model(settings.ollama_model_orchestrator),
        description="Coordinador principal del MVP educativo de piano.",
        instruction=ORCHESTRATOR_PROMPT,
        tools=[list_available_songs],
        sub_agents=[
            build_tutor_agent(),
            build_keyboard_expert_agent(),
            build_practice_coach_agent(),
        ],
    )
