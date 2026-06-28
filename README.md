# Agentic-Proyecto-Final

Repositorio del proyecto universitario organizado desde el inicio como monorepo:

- `backend/`: Google ADK, Ollama, RAG, MIDI y API
- `frontend/`: futura interfaz web tipo chat + visualizador estilo Synthesia

## Estado actual

Ya existe una primera implementación base:

- `backend` con sesiones de chat, canciones y evaluación MIDI
- `frontend` con app inicial en `React + Vite`
- conexión preparada entre ambos vía HTTP

## Recomendación de Python

Usa `Python 3.11`.

Es la opción más segura para este proyecto porque:

- tiene muy buena compatibilidad con `google-adk`, `litellm`, `fastapi` y librerías de RAG
- evita algunos roces de compatibilidad que todavía aparecen a veces con `3.12+`
- sigue siendo moderna y estable para desarrollo local

## Qué instalar en el venv

Desde `backend/`:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
```

Eso instala la base del backend, incluyendo:

- `google-adk`
- `litellm`
- `fastapi`
- `uvicorn`
- `pydantic-settings`
- `sqlalchemy`
- `httpx`
- `chromadb`
- `sentence-transformers`
- `pymupdf`
- `pypdf`
- `mido`
- `python-multipart`
- `pytest`
- `ruff`

## Modelos de Ollama previstos

- `qwen3:4b`
- `qwen3:8b`
- `phi4-mini:3.8b`
- `bge-m3`

## Siguiente paso

Lo siguiente recomendable es sustituir la orquestación local provisional por integración real con `ADK` y después empezar la vista de práctica tipo Synthesia.
