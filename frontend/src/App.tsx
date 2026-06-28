import { useEffect, useState } from "react";

import { ChatPanel } from "./components/ChatPanel";
import { SongsPanel } from "./components/SongsPanel";
import { fetchSongs, sendChatMessage } from "./lib/api";
import { useAppStore } from "./store/appStore";

export function App() {
  const songs = useAppStore((state) => state.songs);
  const setSongs = useAppStore((state) => state.setSongs);
  const sessionId = useAppStore((state) => state.sessionId);
  const setSessionId = useAppStore((state) => state.setSessionId);
  const messages = useAppStore((state) => state.messages);
  const addMessage = useAppStore((state) => state.addMessage);
  const [loadingSongs, setLoadingSongs] = useState(false);
  const [chatLoading, setChatLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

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

  async function handleSendMessage(content: string) {
    addMessage({ role: "user", content, route: null });
    setChatLoading(true);
    setError(null);

    try {
      const response = await sendChatMessage({ message: content, session_id: sessionId });
      if (!sessionId) {
        setSessionId(response.session_id);
      }
      addMessage({ role: "assistant", content: response.response, route: response.route });
    } catch {
      setError("No se pudo enviar el mensaje al backend.");
    } finally {
      setChatLoading(false);
    }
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

      {error ? <div className="notice error">{error}</div> : null}

      <section className="dashboard-grid">
        <ChatPanel
          loading={chatLoading}
          messages={messages}
          onSendMessage={handleSendMessage}
          sessionId={sessionId}
        />
        <SongsPanel loading={loadingSongs} songs={songs} />
      </section>
    </main>
  );
}
