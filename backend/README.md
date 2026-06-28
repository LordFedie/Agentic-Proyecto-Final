# Piano Mentor AI Backend

Backend del MVP universitario para aprendizaje de piano con:

- `Google ADK` para orquestación multiagente
- `Ollama` para inferencia local
- `FastAPI` para la API
- `ChromaDB` para recuperación documental
- `MIDI` para práctica y evaluación

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
```

## Modelos previstos

- `piano-qwen3-4b`
- `piano-qwen3-8b`
- `piano-phi4-mini`
- `bge-m3`

## Runtime de chat

Hay dos modos:

- `CHAT_RUNTIME=local`: usa la orquestacion provisional
- `CHAT_RUNTIME=adk`: intenta usar Google ADK + Ollama y, si falla, cae al modo local

## Modelos Ollama

Para descargar y crear las variantes estables del proyecto, sigue [backend/ollama/README.md](C:/Users/dsanm/OneDrive/Escritorio/Universidad/AgenticAI/Agentic-Proyecto-Final/backend/ollama/README.md).
