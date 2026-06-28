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

- `qwen3:4b`
- `qwen3:8b`
- `phi4-mini:3.8b`
- `bge-m3`
