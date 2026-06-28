from google.adk import Agent

from app.agents.models import build_ollama_model
from app.agents.prompts import KEYBOARD_EXPERT_PROMPT
from app.agents.tools import get_keyboard_specs, search_keyboard_on_web
from app.core.config import get_settings


def build_keyboard_expert_agent() -> Agent:
    settings = get_settings()
    return Agent(
        name="keyboard_expert_agent",
        model=build_ollama_model(settings.ollama_model_keyboard),
        description="Especialista en teclados, pianos digitales y conectividad MIDI.",
        instruction=KEYBOARD_EXPERT_PROMPT,
        tools=[get_keyboard_specs, search_keyboard_on_web],
    )
