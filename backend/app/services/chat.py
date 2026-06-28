from app.schemas.chat import ChatRequest, ChatResponse
from app.services.conversation import ConversationService
from app.services.orchestration import LocalOrchestrationService


class ChatApplicationService:
    """HTTP-facing application service with persistent chat sessions."""

    def __init__(self) -> None:
        self.conversation_service = ConversationService()
        self.orchestrator = LocalOrchestrationService()

    def handle_message(self, request: ChatRequest) -> ChatResponse:
        session = self.conversation_service.get_or_create_session(request.session_id)
        self.conversation_service.add_message(
            session_id=session.session_id,
            role="user",
            content=request.message,
        )
        response, route, sources = self.orchestrator.answer(request.message)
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
            sources=sources,
        )
