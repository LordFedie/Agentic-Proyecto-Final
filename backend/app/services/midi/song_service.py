from pathlib import Path

from app.core.config import get_settings


class SongLibraryService:
    def __init__(self, songs_path: Path | None = None) -> None:
        settings = get_settings()
        self.songs_path = songs_path or settings.songs_path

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
