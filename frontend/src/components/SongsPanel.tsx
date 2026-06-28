import { Song } from "../types";

type SongsPanelProps = {
  loading: boolean;
  songs: Song[];
};

export function SongsPanel(props: SongsPanelProps) {
  const { loading, songs } = props;

  return (
    <section className="panel">
      <div className="panel-header">
        <div>
          <p className="panel-kicker">Biblioteca</p>
          <h2>Canciones MIDI</h2>
        </div>
        <span className="badge">{songs.length} items</span>
      </div>

      {loading ? <div className="empty-state">Cargando canciones...</div> : null}

      {!loading && songs.length === 0 ? (
        <div className="empty-state">
          Todavia no hay archivos `.mid` en `backend/data/songs`.
        </div>
      ) : null}

      <div className="song-list">
        {songs.map((song) => (
          <article className="song-card" key={song.id}>
            <p className="song-title">{song.id}</p>
            <p className="song-meta">{song.filename}</p>
          </article>
        ))}
      </div>
    </section>
  );
}
