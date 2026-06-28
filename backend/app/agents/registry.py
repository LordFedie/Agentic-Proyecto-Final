from app.agents.keyboard_expert import build_keyboard_expert_agent
from app.agents.orchestrator import build_root_agent
from app.agents.practice_coach import build_practice_coach_agent
from app.agents.tutor import build_tutor_agent

root_agent = build_root_agent()
tutor_agent = build_tutor_agent()
keyboard_expert_agent = build_keyboard_expert_agent()
practice_coach_agent = build_practice_coach_agent()
