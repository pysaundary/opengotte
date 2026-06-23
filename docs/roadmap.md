# Roadmap

## MVP

Goal: terminal se basic AI assistant usable ho. Abhi project MVP se pehle scaffold/documentation stage mein hai.

Scope:

- valid Python package
- CLI commands
- provider config
- Ollama local chat
- OpenAI-compatible provider support
- Gemini/Groq support
- basic tests

Out of scope:

- autonomous edits
- long-term memory
- plugin marketplace
- full TUI

## Phase 1: Repo-Aware Chat

Goal: model current repo ke files inspect karke answer de sake.

Tasks:

- workspace file listing
- `.gitignore` aware scanning
- text search
- file read snippets
- context budget management
- command: `gotte ask`

## Phase 2: Agent Tool Loop

Goal: assistant controlled loop mein tools use kare.

Tasks:

- action schema
- tool registry
- runtime loop
- event log
- fake provider tests
- cancellation support

## Phase 3: Safe Editing

Goal: assistant patches bana aur apply kar sake.

Tasks:

- unified diff generation
- patch application
- changed-files summary
- user approval before risky edits
- command: `gotte edit`

## Phase 4: Verification Loop

Goal: assistant changes ke baad tests/lint run kare.

Tasks:

- project command detection
- `pytest`, `ruff`, `mypy` helpers
- failure summarization
- retry logic
- command: `gotte fix`

## Phase 5: Memory

Goal: assistant repo and user preferences remember kare.

Tasks:

- session state
- SQLite event store
- repo summaries
- decision memory
- memory pruning

## Phase 6: TUI

Goal: interactive terminal UI.

Tasks:

- streaming response panel
- file diff panel
- approval prompts
- command output viewer
- session history browser

## Phase 7: Plugins And Skills

Goal: system externally extensible ho.

Tasks:

- plugin manifest
- plugin discovery
- tool registration
- skill instructions
- capability permissions

## Phase 8: Advanced Context

Goal: large repos mein accurate context selection.

Tasks:

- AST-based symbol index
- embeddings or lexical hybrid index
- dependency graph
- test-to-source mapping
- changed-file prioritization
