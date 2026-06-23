# High-Level Design

## Goal

OpenGotte abhi complete product nahi hai. Yeh HLD target system ka big-picture design hai: future mein OpenGotte ek terminal-first AI coding assistant hoga jo user ke workspace mein code samjhe, plan banaye, files edit kare, commands run kare, aur changes verify kare.

Primary target:

- Codex-like coding agent
- OpenClaw-like local/provider-flexible assistant
- Python-native implementation
- pluggable LLM providers
- safe tool execution

## System Context

```text
User
  |
  v
CLI / TUI
  |
  v
Agent Runtime
  |
  +--> LLM Provider Layer
  |      +--> Ollama
  |      +--> llama.cpp server
  |      +--> OpenAI-compatible APIs
  |      +--> Gemini
  |      +--> Groq
  |
  +--> Tool Layer
  |      +--> filesystem
  |      +--> shell
  |      +--> git
  |      +--> search
  |      +--> tests
  |
  +--> Workspace Index
  |
  +--> Memory / Session State
  |
  +--> Event Log
```

## Major Components

### CLI / TUI

Responsibilities:

- user commands parse karna
- config load karna
- agent session start karna
- streaming output dikhana
- approvals collect karna

Target CLI commands:

- `gotte version`
- `gotte providers`
- `gotte chat`
- future: `gotte run`, `gotte review`, `gotte fix`, `gotte index`

### Agent Runtime

Responsibilities:

- user goal ko structured task mein convert karna
- context collect karna
- LLM se next action decide karwana
- tools execute karna
- observation ko loop mein feed karna
- final answer generate karna

Expected loop:

```text
receive goal
load config
inspect workspace
build context
ask model
parse model action
execute tool
record observation
repeat until done / blocked / budget exceeded
verify
respond
```

### LLM Provider Layer

Responsibilities:

- common request/response interface expose karna
- provider-specific HTTP/API details hide karna
- model, temperature, max tokens, base URL, API key handle karna
- streaming support later add karna

Core abstraction:

```text
ChatRequest -> LLMProvider.chat() -> ChatResponse
```

### Tool Layer

Responsibilities:

- filesystem read/write
- shell command execution
- git operations
- test/lint execution
- optional browser/web fetch
- approval policy enforcement

Tool result should always include:

- status
- stdout/stderr or structured payload
- error message
- safe summary for model context

### Workspace Index

Responsibilities:

- project files discover karna
- ignore rules respect karna
- symbols and dependencies index karna
- context selection ko efficient banana

Initial implementation use kar sakti hai:

- `rg`
- file tree scanning
- simple text snippets

Future implementation:

- AST parsing
- embeddings
- language server integration

### Memory / Session State

Responsibilities:

- current task state
- tool history
- decisions
- user preferences
- repo summary

Initial storage:

- in-memory session
- optional SQLite later

### Event Log

Responsibilities:

- every agent action record karna
- debugging/replay support
- audit trail for approvals

Event examples:

- `session.started`
- `llm.requested`
- `tool.called`
- `tool.completed`
- `file.edited`
- `approval.requested`
- `session.completed`

## Data Flow

```text
User prompt
  -> CLI parses command
  -> config selects provider/model
  -> runtime builds context
  -> LLM proposes action
  -> tool executes action
  -> observation stored in event log
  -> runtime loops
  -> final response printed
```

## Non-Goals For MVP

- full IDE replacement
- autonomous internet browsing by default
- multi-user server
- complex plugin marketplace
- deep semantic index on day one

## MVP Success Criteria

- user can ask a coding question about current repo
- agent can inspect files
- agent can propose and apply patches
- agent can run tests/lint
- provider can be swapped from config/env
- actions are logged enough to debug failures
