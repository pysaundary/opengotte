# Provider Architecture

## Decision

OpenGotte ka core provider-agnostic rahega. Agent runtime ko yeh nahi pata hona chahiye ki model Ollama se aa raha hai, llama.cpp se, OpenAI se, Gemini se, ya Groq se.

## Why

Coding assistant ke liye provider flexibility important hai:

- local privacy: Ollama / llama.cpp
- speed and price: Groq
- strong hosted models: OpenAI / Gemini
- fallback support: one provider down ho to doosra use ho sake
- future extensibility: Anthropic, OpenRouter, Azure OpenAI, local vLLM

## Provider Types

### Local Providers

Ollama:

- default local-first option
- endpoint: `/api/chat`
- good for easy setup

llama.cpp server:

- OpenAI-compatible endpoint
- endpoint: `/v1/chat/completions`
- good for lower-level local model control

### Hosted Providers

OpenAI:

- OpenAI-compatible chat completions
- needs API key

Groq:

- OpenAI-compatible API shape
- needs API key
- good latency for supported open models

Gemini:

- Gemini-specific `generateContent` shape
- needs API key

## Common Interface

```text
ChatRequest
  messages
  model
  temperature
  max_tokens

ChatResponse
  content
  model
  provider
  raw
```

## Configuration Matrix

| Provider | Default Base URL | API Key Required | Notes |
|---|---|---:|---|
| `ollama` | `http://localhost:11434` | No | default MVP provider |
| `llama_cpp` | `http://localhost:8080/v1` | No | can accept dummy key depending on server |
| `openai` | `https://api.openai.com/v1` | Yes | OpenAI-compatible |
| `groq` | `https://api.groq.com/openai/v1` | Yes | OpenAI-compatible |
| `gemini` | `https://generativelanguage.googleapis.com/v1beta` | Yes | custom adapter |

## Error Handling

Provider errors should be normalized later into:

- authentication error
- rate limit error
- model not found
- connection error
- timeout
- malformed response

## Streaming

MVP can use non-streaming responses. Future streaming should expose:

```python
async def stream_chat(self, request: ChatRequest) -> AsyncIterator[ChatChunk]:
    ...
```

The runtime should support both:

- `chat()` for simple commands/tests
- `stream_chat()` for interactive UI

## Future Providers

Likely additions:

- Anthropic
- OpenRouter
- Azure OpenAI
- vLLM
- LM Studio
- Mistral

Rule: new provider should not require agent runtime changes.
