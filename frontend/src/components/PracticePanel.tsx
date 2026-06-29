import { SongPracticeData } from "../types";

type PracticePanelProps = {
  loading: boolean;
  practiceData: SongPracticeData | null;
  selectedSongId: string | null;
};

export function PracticePanel(props: PracticePanelProps) {
  const { loading, practiceData, selectedSongId } = props;

  return (
    <section className="panel practice-panel">
      <div className="panel-header">
        <div>
          <p className="panel-kicker">Practica</p>
          <h2>Vista inicial tipo Synthesia</h2>
        </div>
        <span className="badge">{practiceData ? `${practiceData.note_count} notas` : "Sin carga"}</span>
      </div>

      {!selectedSongId ? (
        <div className="empty-state">
          Selecciona una cancion MIDI para cargar su practica y ver el timeline.
        </div>
      ) : null}

      {loading ? <div className="empty-state">Cargando datos MIDI de la cancion...</div> : null}

      {practiceData ? (
        <>
          <div className="practice-summary">
            <article className="summary-card">
              <span className="summary-label">Cancion</span>
              <strong>{practiceData.song_id}</strong>
              <span className="summary-value">{practiceData.filename}</span>
            </article>
            <article className="summary-card">
              <span className="summary-label">Duracion</span>
              <strong>{formatDuration(practiceData.duration_ms)}</strong>
              <span className="summary-value">{practiceData.note_count} eventos MIDI</span>
            </article>
            <article className="summary-card">
              <span className="summary-label">Rango</span>
              <strong>
                {practiceData.lowest_note ?? "-"} - {practiceData.highest_note ?? "-"}
              </strong>
              <span className="summary-value">Notas detectadas en el archivo</span>
            </article>
          </div>

          <div className="timeline-shell">
            <div className="timeline-grid">
              {practiceData.events.slice(0, 80).map((event, index) => {
                const noteRange =
                  (practiceData.highest_note ?? 0) - (practiceData.lowest_note ?? 0) || 1;
                const horizontalStart =
                  (event.start_ms / Math.max(practiceData.duration_ms, 1)) * 100;
                const width = (event.duration_ms / Math.max(practiceData.duration_ms, 1)) * 100;
                const verticalOffset =
                  ((event.note - (practiceData.lowest_note ?? event.note)) / noteRange) * 100;

                return (
                  <div
                    className="timeline-note"
                    key={`${event.note}-${event.start_ms}-${index}`}
                    style={{
                      left: `${horizontalStart}%`,
                      width: `${Math.max(width, 0.8)}%`,
                      bottom: `${verticalOffset}%`,
                    }}
                    title={`Nota ${event.note} | inicio ${event.start_ms} ms | duracion ${event.duration_ms} ms`}
                  />
                );
              })}
            </div>
          </div>

          <p className="practice-footnote">
            Esta es la primera vista de practica: ya muestra la estructura temporal del MIDI.
            El siguiente paso sera reproducir progreso, conectar teclado MIDI y evaluar desempeno.
          </p>
        </>
      ) : null}
    </section>
  );
}

function formatDuration(durationMs: number): string {
  const totalSeconds = Math.round(durationMs / 1000);
  const minutes = Math.floor(totalSeconds / 60);
  const seconds = totalSeconds % 60;
  return `${minutes}:${seconds.toString().padStart(2, "0")}`;
}
