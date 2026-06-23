
# OpenGotte

Python-native AI coding assistant scaffold.

## Run

```bash
uv sync
uv run gotte
```

## Chat

Default provider is local Ollama:

```bash
ollama pull llama3.2
uv run gotte chat "explain this repo"
```

Provider overrides:

```bash
uv run gotte chat "write a pytest" --provider ollama --model llama3.2
uv run gotte chat "write a shell script" --provider llama_cpp --model local-model
OPENAI_API_KEY=... uv run gotte chat "review this function" --provider openai --model gpt-4.1-mini
GROQ_API_KEY=... uv run gotte chat "make it faster" --provider groq --model llama-3.3-70b-versatile
GEMINI_API_KEY=... uv run gotte chat "summarize this" --provider gemini --model gemini-2.0-flash
```

Supported providers:

```bash
uv run gotte providers
```

## Config

Edit `configs/default.toml` or point to another file:

```bash
uv run gotte chat "hello" --config configs/default.toml
```

Environment overrides:

```bash
OPENGOTTE_PROVIDER=groq
OPENGOTTE_MODEL=llama-3.3-70b-versatile
OPENGOTTE_BASE_URL=http://localhost:8080/v1
OPENGOTTE_API_KEY=...
```
