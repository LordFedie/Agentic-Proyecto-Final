import asyncio

from app.core.config import get_settings
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.adk_runtime import AdkChatRuntime
from app.services.conversation import ConversationService
from app.services.orchestration import LocalOrchestrationService


class ChatApplicationService:
    """HTTP-facing application service with persistent chat sessions."""

    def __init__(self) -> None:
        self.settings = get_settings()
        self.conversation_service = ConversationService()
        self.orchestrator = LocalOrchestrationService()
        self.adk_runtime = AdkChatRuntime()

    def handle_message(self, request: ChatRequest) -> ChatResponse:
        session = self.conversation_service.get_or_create_session(request.session_id)
        self.conversation_service.add_message(
            session_id=session.session_id,
            role="user",
            content=request.message,
        )
        response, route, sources, runtime_used = self._generate_response(
            session_id=session.session_id,
            message=request.message,
        )
        self.conversation_service.add_message(
            session_id=session.session_id,
            role="assistant",
            content=response,
            route=route,
        )
        return ChatResponse(
            session_id=session.session_id,
            response=response,
            route=route,
            runtime_used=runtime_used,
            sources=sources,
        )

    def _generate_response(self, session_id: str, message: str) -> tuple[str, str, list[str], str]:
        runtime = self.settings.chat_runtime.strip().lower()
        if runtime == "adk":
            try:
                result = asyncio.run(self.adk_runtime.answer(session_id=session_id, user_message=message))
                return result.response, result.route, result.sources, "adk"
            except Exception:
                response, route, sources = self.orchestrator.answer(message)
                return response, route, [*sources, "fallback:local"], "local"

        response, route, sources = self.orchestrator.answer(message)
        return response, route, sources, "local"

    def get_runtime_status(self) -> dict:
        return self.adk_runtime.get_status(self.settings.chat_runtime.strip().lower())
