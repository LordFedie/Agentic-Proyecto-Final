from app.db.models import PracticeSession
from app.db.session import SessionLocal
from app.schemas.chat import PracticeEvaluationRequest, PracticeEvaluationResponse


class PracticeSessionService:
    def save_evaluation(
        self,
        request: PracticeEvaluationRequest,
        result: PracticeEvaluationResponse,
    ) -> None:
        with SessionLocal() as db:
            db.add(
                PracticeSession(
                    session_id=request.session_id,
                    song_id=request.song_id,
                    user_id=request.user_id,
                    tempo_bpm=request.tempo_bpm,
                    note_accuracy=result.note_accuracy,
                    timing_accuracy=result.timing_accuracy,
                    feedback=result.summary,
                )
            )
            db.commit()
