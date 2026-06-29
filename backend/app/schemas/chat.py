from datetime import datetime

from pydantic import BaseModel, Field


class ChatSessionCreateRequest(BaseModel):
    title: str | None = Field(default=None, max_length=200)


class ChatSessionResponse(BaseModel):
    session_id: str
    title: str
    created_at: datetime
    updated_at: datetime


class ChatMessageItem(BaseModel):
    role: str
    content: str
    route: str | None = None
    created_at: datetime


class ChatHistoryResponse(BaseModel):
    session: ChatSessionResponse
    messages: list[ChatMessageItem]


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    session_id: str | None = None


class ChatResponse(BaseModel):
    session_id: str
    response: str
    route: str
    runtime_used: str
    sources: list[str] = Field(default_factory=list)


class RuntimeStatusResponse(BaseModel):
    configured_runtime: str
    active_runtime: str
    adk_available: bool
    adk_error: str | None = None


class SongItem(BaseModel):
    id: str
    filename: str
    path: str


class SongListResponse(BaseModel):
    songs: list[SongItem]


class SongDetailResponse(BaseModel):
    found: bool
    song_id: str
    filename: str | None = None
    path: str | None = None


class SongPracticeResponse(BaseModel):
    song_id: str
    filename: str
    note_count: int
    duration_ms: int
    lowest_note: int | None = None
    highest_note: int | None = None
    events: list["MidiEvent"]


class MidiEvent(BaseModel):
    note: int = Field(ge=0, le=127)
    start_ms: int = Field(ge=0)
    duration_ms: int = Field(ge=1)
    velocity: int = Field(ge=0, le=127, default=64)


class PracticeEvaluationRequest(BaseModel):
    expected_events: list[MidiEvent]
    played_events: list[MidiEvent]
    tempo_bpm: float = Field(gt=0)
    session_id: str | None = None
    song_id: str = Field(min_length=1)
    user_id: str | None = None


class PracticeEvaluationResponse(BaseModel):
    summary: str
    note_accuracy: float
    timing_accuracy: float
    missed_notes: int
    extra_notes: int
    average_timing_error_ms: float
    suggested_focus: str
