import { FormEvent, useState } from "react";

import { ChatMessage } from "../types";

type ChatPanelProps = {
  loading: boolean;
  messages: ChatMessage[];
  onSendMessage: (content: string) => Promise<void>;
  sessionId: string | null;
};

export function ChatPanel(props: ChatPanelProps) {
  const { loading, messages, onSendMessage, sessionId } = props;
  const [draft, setDraft] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmed = draft.trim();
    if (!trimmed || loading) {
      return;
    }

    setDraft("");
    await onSendMessage(trimmed);
  }

  return (
    <section className="panel">
      <div className="panel-header">
        <div>
          <p className="panel-kicker">Chat</p>
          <h2>Tutor y orquestador</h2>
        </div>
        <span className="badge">{sessionId ? "Sesion activa" : "Sesion nueva"}</span>
      </div>

      <div className="chat-thread">
        {messages.length === 0 ? (
          <div className="empty-state">
            Pregunta por tecnica, ejercicios, canciones MIDI o modelos de teclado.
          </div>
        ) : null}

        {messages.map((message, index) => (
          <article
            className={`chat-bubble ${message.role === "assistant" ? "assistant" : "user"}`}
            key={`${message.role}-${index}-${message.content.slice(0, 18)}`}
          >
            <p className="chat-role">{message.role === "assistant" ? "Sistema" : "Tu"}</p>
            <p>{message.content}</p>
            <div className="message-tags">
              {message.route ? <span className="route-tag">{message.route}</span> : null}
              {message.runtimeUsed ? <span className="route-tag">{message.runtimeUsed}</span> : null}
            </div>
          </article>
        ))}
      </div>

      <form className="chat-form" onSubmit={handleSubmit}>
        <textarea
          className="chat-input"
          placeholder="Ejemplo: Recomiendame un teclado Yamaha para empezar"
          rows={4}
          value={draft}
          onChange={(event) => setDraft(event.target.value)}
        />
        <button className="primary-button" disabled={loading} type="submit">
          {loading ? "Enviando..." : "Enviar"}
        </button>
      </form>
    </section>
  );
}
