from fastapi import APIRouter, HTTPException

from app.schemas.chat import (
    ChatHistoryResponse,
    ChatRequest,
    ChatResponse,
    ChatSessionCreateRequest,
    ChatSessionResponse,
    PracticeEvaluationRequest,
    PracticeEvaluationResponse,
    RuntimeStatusResponse,
    SongDetailResponse,
    SongListResponse,
    SongPracticeResponse,
)
from app.services.chat import ChatApplicationService
from app.services.conversation import ConversationService
from app.services.midi.evaluator import MidiPerformanceEvaluator
from app.services.midi.song_service import SongLibraryService
from app.services.practice import PracticeSessionService

api_router = APIRouter()
chat_service = ChatApplicationService()
conversation_service = ConversationService()
song_service = SongLibraryService()
performance_evaluator = MidiPerformanceEvaluator()
practice_service = PracticeSessionService()


@api_router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@api_router.get("/runtime/status", response_model=RuntimeStatusResponse)
def get_runtime_status() -> RuntimeStatusResponse:
    return RuntimeStatusResponse(**chat_service.get_runtime_status())


@api_router.post("/chat/sessions", response_model=ChatSessionResponse)
def create_chat_session(request: ChatSessionCreateRequest) -> ChatSessionResponse:
    return conversation_service.create_session(title=request.title)


@api_router.get("/chat/sessions/{session_id}", response_model=ChatHistoryResponse)
def get_chat_session(session_id: str) -> ChatHistoryResponse:
    history = conversation_service.get_history(session_id)
    if history is None:
        raise HTTPException(status_code=404, detail="session not found")
    return history


@api_router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    return chat_service.handle_message(request)


@api_router.get("/songs", response_model=SongListResponse)
def list_songs() -> SongListResponse:
    return SongListResponse(songs=song_service.list_songs())


@api_router.get("/songs/{song_id}", response_model=SongDetailResponse)
def get_song(song_id: str) -> SongDetailResponse:
    song = song_service.get_song(song_id)
    if not song["found"]:
        raise HTTPException(status_code=404, detail="song not found")
    return SongDetailResponse(**song)


@api_router.get("/songs/{song_id}/practice", response_model=SongPracticeResponse)
def get_song_practice(song_id: str) -> SongPracticeResponse:
    payload = song_service.get_song_practice_payload(song_id)
    if not payload["found"]:
        raise HTTPException(status_code=404, detail="song not found")
    return SongPracticeResponse(**{key: value for key, value in payload.items() if key != "found"})


@api_router.post("/practice/evaluate", response_model=PracticeEvaluationResponse)
def evaluate_practice(request: PracticeEvaluationRequest) -> PracticeEvaluationResponse:
    if not request.expected_events:
        raise HTTPException(status_code=400, detail="expected_events cannot be empty")

    result = performance_evaluator.evaluate(
        expected_events=request.expected_events,
        played_events=request.played_events,
        tempo_bpm=request.tempo_bpm,
    )
    practice_service.save_evaluation(request=request, result=result)
    return result
