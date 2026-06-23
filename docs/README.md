# OpenGotte Documentation

OpenGotte abhi early-stage scaffold hai. Yeh docs target architecture define karte hain: humein future mein ek Python-native AI coding assistant banana hai jo Codex/OpenClaw jaisi workflow de.

- local ya hosted LLM provider se reasoning
- workspace ko safely read/edit karna
- tools execute karna with approval/sandbox rules
- agent loop chalana: plan, act, observe, verify
- plugins/skills se capabilities extend karna
- terminal-first UX with future TUI support

## Documents

- [Start Here](start-here.md)
- [Glossary](glossary.md)
- [Product Requirements](requirements.md)
- [Repository Structure](repo-structure.md)
- [High-Level Design](architecture/hld.md)
- [Low-Level Design](design/lld.md)
- [Provider Architecture](architecture/providers.md)
- [Agent Loop](architecture/agent-loop.md)
- [Tool System](architecture/tools.md)
- [Implementation Plan](implementation-plan.md)
- [Development Cycle](development-cycle.md)
- [Roadmap](roadmap.md)
- [ADR Template](adr/0000-template.md)
- [ADR 0001: Provider-Agnostic LLM Layer](adr/0001-provider-agnostic-llm-layer.md)

## Design Principles

- Local-first by default: Ollama/llama.cpp should work without cloud dependency.
- Provider-agnostic core: OpenAI, Groq, Gemini, Ollama, llama.cpp must be interchangeable.
- Tool safety: shell/file/network actions need clear policy boundaries.
- Small reliable modules: agent, LLM, tools, workspace, memory, events, plugins should stay decoupled.
- Testable behavior: provider adapters and agent loop should be mockable without real API calls.

## Current Status

Abhi project mein mostly skeleton hai:

- Python package setup
- CLI entrypoint idea
- folders for future modules
- config/provider design direction
- documentation for build plan

Abhi complete Codex/OpenClaw clone nahi bana hai. Yeh docs development ke liye blueprint hain.
