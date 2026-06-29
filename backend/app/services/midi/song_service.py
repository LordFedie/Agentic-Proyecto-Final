from pathlib import Path

from app.core.config import get_settings
from app.services.midi.parser import MidiParser


class SongLibraryService:
    def __init__(self, songs_path: Path | None = None) -> None:
        settings = get_settings()
        self.songs_path = songs_path or settings.songs_path
        self.parser = MidiParser()

    def list_songs(self) -> list[dict]:
        if not self.songs_path.exists():
            return []

        songs: list[dict] = []
        for file_path in sorted(self.songs_path.glob("*.mid")):
            songs.append(
                {
                    "id": file_path.stem,
                    "filename": file_path.name,
                    "path": str(file_path),
                }
            )
        return songs

    def get_song(self, song_id: str) -> dict:
        song_path = self.songs_path / f"{song_id}.mid"
        if not song_path.exists():
            return {"found": False, "song_id": song_id}
        return {
            "found": True,
            "song_id": song_id,
            "filename": song_path.name,
            "path": str(song_path),
        }

    def get_song_practice_payload(self, song_id: str) -> dict:
        song = self.get_song(song_id)
        if not song["found"]:
            return {"found": False, "song_id": song_id}

        events = self.parser.load_events(Path(song["path"]))
        note_values = [event.note for event in events]
        duration_ms = 0
        if events:
            duration_ms = max(event.start_ms + event.duration_ms for event in events)

        return {
            "found": True,
            "song_id": song["song_id"],
            "filename": song["filename"],
            "note_count": len(events),
            "duration_ms": duration_ms,
            "lowest_note": min(note_values) if note_values else None,
            "highest_note": max(note_values) if note_values else None,
            "events": events,
        }
