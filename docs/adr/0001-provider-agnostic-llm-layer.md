# ADR 0001: Provider-Agnostic LLM Layer

## Status

Accepted

## Context

OpenGotte ko multiple model providers support karne hain:

- Ollama
- llama.cpp
- OpenAI
- Groq
- Gemini

Agent runtime agar provider-specific API details jaane ga, to future providers add karna hard hoga aur tests brittle ho jayenge.

## Decision

Core runtime ek provider-neutral interface use karega:

```text
ChatRequest -> LLMProvider -> ChatResponse
```

Provider adapters API-specific payload conversion handle karenge.

OpenAI-compatible providers ek shared adapter use kar sakte hain:

- OpenAI
- Groq
- llama.cpp server
- future: OpenRouter, vLLM, LM Studio

Gemini aur Ollama custom adapters rahenge because unki API shape different hai.

## Consequences

Positive:

- runtime provider-independent rahega
- local-first and hosted providers dono support honge
- unit tests fake provider se easy honge
- new provider add karna low-risk hoga

Negative:

- provider-specific advanced features initially expose nahi honge
- common abstraction ko carefully evolve karna padega
- streaming ke liye separate interface add karna padega

Neutral:

- raw provider response `ChatResponse.raw` mein preserve hoga for debugging

## Alternatives Considered

- Direct OpenAI SDK everywhere: simple but vendor lock-in.
- LangChain/LlamaIndex dependency: fast start but heavy abstraction and less control.
- Provider-specific runtime branches: quick initially but hard to maintain.
