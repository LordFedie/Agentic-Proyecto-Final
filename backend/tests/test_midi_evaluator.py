from app.schemas.chat import MidiEvent
from app.services.midi.evaluator import MidiPerformanceEvaluator


def test_evaluator_returns_perfect_accuracy_for_identical_sequences() -> None:
    evaluator = MidiPerformanceEvaluator()
    expected = [
        MidiEvent(note=60, start_ms=0, duration_ms=400),
        MidiEvent(note=62, start_ms=500, duration_ms=400),
    ]
    played = [
        MidiEvent(note=60, start_ms=0, duration_ms=400),
        MidiEvent(note=62, start_ms=500, duration_ms=400),
    ]

    result = evaluator.evaluate(expected_events=expected, played_events=played, tempo_bpm=80)

    assert result.note_accuracy == 1.0
    assert result.timing_accuracy == 1.0
    assert result.missed_notes == 0
    assert result.extra_notes == 0
