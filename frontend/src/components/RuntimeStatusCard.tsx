import { RuntimeStatus } from "../types";

type RuntimeStatusCardProps = {
  status: RuntimeStatus | null;
};

export function RuntimeStatusCard(props: RuntimeStatusCardProps) {
  const { status } = props;

  if (!status) {
    return (
      <section className="status-strip loading">
        <span className="status-dot muted" />
        <p>Consultando estado del runtime...</p>
      </section>
    );
  }

  const usingAdk = status.active_runtime === "adk";

  return (
    <section className={`status-strip ${usingAdk ? "ok" : "warning"}`}>
      <span className={`status-dot ${usingAdk ? "ok" : "warning"}`} />
      <div>
        <p className="status-title">
          Runtime activo: {usingAdk ? "ADK + Ollama" : "Local fallback"}
        </p>
        <p className="status-copy">
          Configurado: <strong>{status.configured_runtime}</strong>. ADK disponible:{" "}
          <strong>{status.adk_available ? "si" : "no"}</strong>.
        </p>
        {status.adk_error ? <p className="status-error">Detalle: {status.adk_error}</p> : null}
      </div>
    </section>
  );
}
