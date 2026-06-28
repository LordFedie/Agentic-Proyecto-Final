from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.services.orchestration import detect_route


@dataclass
class AdkRuntimeResult:
    response: str
    route: str
    sources: list[str]


class AdkChatRuntime:
    """
    Lightweight adapter around Google ADK.

    The implementation is intentionally defensive because local environments can
    differ in installed ADK versions and optional dependencies.
    """

    def __init__(self) -> None:
        self._runner: Any | None = None
        self._session_service: Any | None = None
        self._root_agent: Any | None = None
        self._imports_ready = False
        self._last_error: str | None = None
        self._initialize()

    @property
    def available(self) -> bool:
        return self._imports_ready and self._runner is not None and self._session_service is not None

    @property
    def last_error(self) -> str | None:
        return self._last_error

    async def answer(self, session_id: str, user_message: str) -> AdkRuntimeResult:
        if not self.available:
            raise RuntimeError(self._last_error or "ADK runtime is not available")

        try:
            from google.genai.types import Content, Part
        except Exception as exc:  # pragma: no cover - depends on local env
            raise RuntimeError(f"Unable to import google.genai types: {exc}") from exc

        await self._ensure_session(session_id=session_id)

        content = Content(role="user", parts=[Part(text=user_message)])
        collected_parts: list[str] = []
        detected_route = detect_route(user_message)

        async for event in self._runner.run_async(  # type: ignore[union-attr]
            user_id="local-user",
            session_id=session_id,
            new_message=content,
        ):
            collected_parts.extend(self._extract_text_from_event(event))

            author = getattr(event, "author", None)
            if isinstance(author, str) and author:
                detected_route = self._map_author_to_route(author, fallback=detected_route)

        response = "\n".join(part.strip() for part in collected_parts if part and part.strip()).strip()
        if not response:
            response = (
                "El runtime ADK no devolvio texto util. Revisa que Ollama este corriendo y que "
                "los modelos configurados existan localmente."
            )

        return AdkRuntimeResult(
            response=response,
            route=detected_route,
            sources=["adk:root_agent"],
        )

    def get_status(self, configured_runtime: str) -> dict[str, Any]:
        active_runtime = "adk" if self.available and configured_runtime == "adk" else "local"
        return {
            "configured_runtime": configured_runtime,
            "active_runtime": active_runtime,
            "adk_available": self.available,
            "adk_error": self._last_error,
        }

    def _initialize(self) -> None:
        try:
            from google.adk.runners import Runner
            from google.adk.sessions import InMemorySessionService

            from app.agents.registry import root_agent

            self._root_agent = root_agent
            self._session_service = InMemorySessionService()
            self._runner = Runner(
                agent=self._root_agent,
                app_name="piano-mentor-ai",
                session_service=self._session_service,
            )
            self._imports_ready = True
            self._last_error = None
        except Exception as exc:  # pragma: no cover - depends on local env
            self._imports_ready = False
            self._last_error = str(exc)

    async def _ensure_session(self, session_id: str) -> None:
        try:
            await self._session_service.create_session(  # type: ignore[union-attr]
                app_name="piano-mentor-ai",
                user_id="local-user",
                session_id=session_id,
            )
        except Exception:
            return

    @staticmethod
    def _extract_text_from_event(event: Any) -> list[str]:
        texts: list[str] = []
        maybe_content = getattr(event, "content", None)
        if maybe_content is not None:
            for part in getattr(maybe_content, "parts", []) or []:
                text = getattr(part, "text", None)
                if isinstance(text, str) and text.strip():
                    texts.append(text)

        maybe_text = getattr(event, "text", None)
        if isinstance(maybe_text, str) and maybe_text.strip():
            texts.append(maybe_text)

        maybe_message = getattr(event, "message", None)
        if isinstance(maybe_message, str) and maybe_message.strip():
            texts.append(maybe_message)

        return texts

    @staticmethod
    def _map_author_to_route(author: str, fallback: str) -> str:
        normalized = author.lower()
        if "keyboard" in normalized:
            return "keyboard_expert"
        if "practice" in normalized:
            return "practice_coach"
        if "tutor" in normalized:
            return "tutor"
        return fallback
