from datetime import datetime

from sqlalchemy import select

from app.db.models import ChatMessage, ChatSession
from app.db.session import SessionLocal
from app.schemas.chat import ChatHistoryResponse, ChatMessageItem, ChatSessionResponse


class ConversationService:
    def create_session(self, title: str | None = None) -> ChatSessionResponse:
        with SessionLocal() as db:
            session = ChatSession(title=title or "Nueva conversacion")
            db.add(session)
            db.commit()
            db.refresh(session)
            return self._map_session(session)

    def get_or_create_session(self, session_id: str | None) -> ChatSessionResponse:
        if session_id:
            existing = self.get_session(session_id)
            if existing:
                return existing
        return self.create_session()

    def get_session(self, session_id: str) -> ChatSessionResponse | None:
        with SessionLocal() as db:
            session = db.get(ChatSession, session_id)
            if session is None:
                return None
            return self._map_session(session)

    def add_message(self, session_id: str, role: str, content: str, route: str | None = None) -> None:
        with SessionLocal() as db:
            session = db.get(ChatSession, session_id)
            if session is None:
                return

            session.updated_at = datetime.utcnow()
            db.add(
                ChatMessage(
                    session_id=session_id,
                    role=role,
                    content=content,
                    route=route,
                )
            )
            db.commit()

    def get_history(self, session_id: str) -> ChatHistoryResponse | None:
        with SessionLocal() as db:
            session = db.get(ChatSession, session_id)
            if session is None:
                return None

            statement = (
                select(ChatMessage)
                .where(ChatMessage.session_id == session_id)
                .order_by(ChatMessage.created_at.asc(), ChatMessage.id.asc())
            )
            messages = db.scalars(statement).all()
            return ChatHistoryResponse(
                session=self._map_session(session),
                messages=[
                    ChatMessageItem(
                        role=item.role,
                        content=item.content,
                        route=item.route,
                        created_at=item.created_at,
                    )
                    for item in messages
                ],
            )

    @staticmethod
    def _map_session(session: ChatSession) -> ChatSessionResponse:
        return ChatSessionResponse(
            session_id=session.id,
            title=session.title,
            created_at=session.created_at,
            updated_at=session.updated_at,
        )
