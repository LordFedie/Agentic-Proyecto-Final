from dataclasses import dataclass

from app.schemas.chat import MidiEvent, PracticeEvaluationResponse


@dataclass
class MatchedEvent:
    expected: MidiEvent
    played: MidiEvent
    timing_error_ms: int


class MidiPerformanceEvaluator:
    def evaluate(
        self,
        expected_events: list[MidiEvent],
        played_events: list[MidiEvent],
        tempo_bpm: float,
    ) -> PracticeEvaluationResponse:
        matches, missed_notes, extra_notes = self._match_events(expected_events, played_events)
        average_timing_error = (
            sum(abs(match.timing_error_ms) for match in matches) / len(matches) if matches else 0.0
        )

        note_accuracy = len(matches) / len(expected_events) if expected_events else 0.0
        timing_accuracy = max(0.0, 1.0 - (average_timing_error / 250.0))

        suggested_focus = self._suggest_focus(
            note_accuracy=note_accuracy,
            timing_accuracy=timing_accuracy,
            missed_notes=missed_notes,
            extra_notes=extra_notes,
        )
        summary = (
            f"Precision de notas: {note_accuracy:.0%}. "
            f"Precision temporal: {timing_accuracy:.0%}. "
            f"Tempo trabajado: {tempo_bpm:.1f} BPM."
        )

        return PracticeEvaluationResponse(
            summary=summary,
            note_accuracy=round(note_accuracy, 4),
            timing_accuracy=round(timing_accuracy, 4),
            missed_notes=missed_notes,
            extra_notes=extra_notes,
            average_timing_error_ms=round(average_timing_error, 2),
            suggested_focus=suggested_focus,
        )

    def _match_events(
        self,
        expected_events: list[MidiEvent],
        played_events: list[MidiEvent],
    ) -> tuple[list[MatchedEvent], int, int]:
        unmatched_played = played_events.copy()
        matches: list[MatchedEvent] = []
        missed_notes = 0

        for expected in expected_events:
            candidate = self._find_best_candidate(expected, unmatched_played)
            if candidate is None:
                missed_notes += 1
                continue

            unmatched_played.remove(candidate)
            matches.append(
                MatchedEvent(
                    expected=expected,
                    played=candidate,
                    timing_error_ms=candidate.start_ms - expected.start_ms,
                )
            )

        extra_notes = len(unmatched_played)
        return matches, missed_notes, extra_notes

    @staticmethod
    def _find_best_candidate(expected: MidiEvent, played_events: list[MidiEvent]) -> MidiEvent | None:
        same_note = [event for event in played_events if event.note == expected.note]
        if not same_note:
            return None
        return min(same_note, key=lambda event: abs(event.start_ms - expected.start_ms))

    @staticmethod
    def _suggest_focus(
        note_accuracy: float,
        timing_accuracy: float,
        missed_notes: int,
        extra_notes: int,
    ) -> str:
        if note_accuracy < 0.75:
            return "Baja el tempo y practica manos separadas para asegurar notas correctas."
        if timing_accuracy < 0.75:
            return "Trabaja con metronomo y repite compases cortos para estabilizar el pulso."
        if missed_notes > 0 or extra_notes > 0:
            return "Refuerza la lectura y la anticipacion visual de las proximas notas."
        return "Buen trabajo. Puedes subir ligeramente el tempo y mantener la misma precision."
