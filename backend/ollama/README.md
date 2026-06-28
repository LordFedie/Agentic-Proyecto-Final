# Ollama models

Esta carpeta contiene variantes locales pensadas para el proyecto.

La idea es priorizar:

- menos consumo de memoria
- menos respuestas raras o con artefactos
- mas estabilidad, aunque la inferencia tarde un poco mas

## 1. Descargar modelos base

```bash
ollama pull qwen3:4b
ollama pull qwen3:8b
ollama pull phi4-mini:3.8b
ollama pull bge-m3
```

## 2. Crear variantes estables para el proyecto

Desde `backend/ollama/`:

```bash
ollama create piano-qwen3-4b -f Modelfile.qwen3-4b
ollama create piano-qwen3-8b -f Modelfile.qwen3-8b
ollama create piano-phi4-mini -f Modelfile.phi4-mini
```

## 3. Por que esta configuracion

Se usan ajustes conservadores:

- `temperature` baja: menos divagacion y menos texto extrano
- `top_p` y `top_k` contenidos: respuestas mas estables
- `num_ctx 8192`: baja uso de memoria frente a contextos enormes
- `repeat_penalty`: ayuda a reducir bucles o repeticiones raras

## 4. Activar runtime ADK real

En `backend/.env`:

```env
CHAT_RUNTIME=adk
OLLAMA_MODEL_ORCHESTRATOR=piano-qwen3-4b
OLLAMA_MODEL_TUTOR=piano-qwen3-8b
OLLAMA_MODEL_KEYBOARD=piano-qwen3-4b
OLLAMA_MODEL_PRACTICE=piano-phi4-mini
OLLAMA_EMBEDDING_MODEL=bge-m3
```
