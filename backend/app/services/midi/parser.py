from pathlib import Path

import mido

from app.schemas.chat import MidiEvent


class MidiParser:
    def load_events(self, midi_path: Path) -> list[MidiEvent]:
        midi_file = mido.MidiFile(midi_path)
        current_time_ms = 0
        active_notes: dict[int, tuple[int, int]] = {}
        events: list[MidiEvent] = []

        for message in midi_file:
            current_time_ms += int(message.time * 1000)
            if message.type == "note_on" and message.velocity > 0:
                active_notes[message.note] = (current_time_ms, message.velocity)
            elif message.type in {"note_off", "note_on"} and message.note in active_notes:
                start_ms, velocity = active_notes.pop(message.note)
                events.append(
                    MidiEvent(
                        note=message.note,
                        start_ms=start_ms,
                        duration_ms=max(1, current_time_ms - start_ms),
                        velocity=velocity,
                    )
                )

        return sorted(events, key=lambda item: item.start_ms)
