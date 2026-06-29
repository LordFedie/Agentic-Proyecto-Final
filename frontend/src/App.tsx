import { useEffect, useState } from "react";

import { ChatPanel } from "./components/ChatPanel";
import { PracticePanel } from "./components/PracticePanel";
import { RuntimeStatusCard } from "./components/RuntimeStatusCard";
import { SongsPanel } from "./components/SongsPanel";
import { fetchRuntimeStatus, fetchSongPractice, fetchSongs, sendChatMessage } from "./lib/api";
import { useAppStore } from "./store/appStore";

export function App() {
  const songs = useAppStore((state) => state.songs);
  const setSongs = useAppStore((state) => state.setSongs);
  const runtimeStatus = useAppStore((state) => state.runtimeStatus);
  const setRuntimeStatus = useAppStore((state) => state.setRuntimeStatus);
  const sessionId = useAppStore((state) => state.sessionId);
  const setSessionId = useAppStore((state) => state.setSessionId);
  const messages = useAppStore((state) => state.messages);
  const addMessage = useAppStore((state) => state.addMessage);
  const selectedSongId = useAppStore((state) => state.selectedSongId);
  const setSelectedSongId = useAppStore((state) => state.setSelectedSongId);
  const selectedSongPractice = useAppStore((state) => state.selectedSongPractice);
  const setSelectedSongPractice = useAppStore((state) => state.setSelectedSongPractice);
  const [loadingSongs, setLoadingSongs] = useState(false);
  const [loadingPractice, setLoadingPractice] = useState(false);
  const [chatLoading, setChatLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchRuntimeStatus()
      .then((status) => {
        setRuntimeStatus(status);
      })
      .catch(() => {
        setError("No se pudo consultar el estado del runtime.");
      });
  }, [setRuntimeStatus]);

  useEffect(() => {
    setLoadingSongs(true);
    fetchSongs()
      .then((response) => {
        setSongs(response.songs);
      })
      .catch(() => {
        setError("No se pudieron cargar las canciones.");
      })
      .finally(() => {
        setLoadingSongs(false);
      });
  }, [setSongs]);

  useEffect(() => {
    if (!selectedSongId) {
      return;
    }

    setLoadingPractice(true);
    fetchSongPractice(selectedSongId)
      .then((payload) => {
        setSelectedSongPractice(payload);
      })
      .catch(() => {
        setError("No se pudo cargar la practica de la cancion seleccionada.");
      })
      .finally(() => {
        setLoadingPractice(false);
      });
  }, [selectedSongId, setSelectedSongPractice]);

  async function handleSendMessage(content: string) {
    addMessage({ role: "user", content, route: null });
    setChatLoading(true);
    setError(null);

    try {
      const response = await sendChatMessage({ message: content, session_id: sessionId });
      if (!sessionId) {
        setSessionId(response.session_id);
      }
      setRuntimeStatus({
        configured_runtime: runtimeStatus?.configured_runtime ?? "unknown",
        active_runtime: response.runtime_used,
        adk_available: runtimeStatus?.adk_available ?? response.runtime_used === "adk",
        adk_error:
          response.runtime_used === "local" && runtimeStatus?.configured_runtime === "adk"
            ? runtimeStatus?.adk_error ?? "Se uso fallback local."
            : runtimeStatus?.adk_error ?? null,
      });
      addMessage({
        role: "assistant",
        content: response.response,
        route: response.route,
        runtimeUsed: response.runtime_used,
        sources: response.sources,
      });
    } catch {
      setError("No se pudo enviar el mensaje al backend.");
    } finally {
      setChatLoading(false);
    }
  }

  function handleSelectSong(songId: string) {
    setError(null);
    setSelectedSongId(songId);
  }

  return (
    <main className="app-shell">
      <section className="hero-card">
        <p className="eyebrow">Piano Mentor AI</p>
        <h1>Aprendizaje de piano con agentes, MIDI y practica guiada</h1>
        <p className="hero-copy">
          Base visual del MVP. Desde aqui podremos conversar con el tutor, revisar canciones
          MIDI y luego abrir la practica estilo Synthesia.
        </p>
      </section>

      <RuntimeStatusCard status={runtimeStatus} />

      {error ? <div className="notice error">{error}</div> : null}

      <section className="dashboard-grid">
        <ChatPanel
          loading={chatLoading}
          messages={messages}
          onSendMessage={handleSendMessage}
          sessionId={sessionId}
        />
        <SongsPanel
          loading={loadingSongs}
          onSelectSong={handleSelectSong}
          selectedSongId={selectedSongId}
          songs={songs}
        />
      </section>

      <section className="practice-section">
        <PracticePanel
          loading={loadingPractice}
          practiceData={selectedSongPractice}
          selectedSongId={selectedSongId}
        />
      </section>
    </main>
  );
}
