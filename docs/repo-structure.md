# Repository Structure

Yeh file explain karti hai ki kaunsa folder kis kaam ke liye hoga.

## Top Level

```text
opengotte/
  configs/
  docs/
  examples/
  scripts/
  src/
  tests/
  pyproject.toml
  README.md
```

## `configs/`

Configuration files.

Expected files:

- `default.toml`: default app config
- `logging.toml`: logging config

Example config:

```toml
[llm]
provider = "ollama"
model = "llama3.2"
base_url = "http://localhost:11434"
```

## `docs/`

Development documentation.

Important subfolders:

- `architecture/`: high-level architecture
- `design/`: low-level implementation design
- `adr/`: architecture decision records

## `examples/`

Example usage and sample workspaces.

Future examples:

- basic chat
- repo ask
- bug fix
- custom provider config

## `scripts/`

Developer automation scripts.

Future scripts:

- setup local dev
- run all checks
- generate docs index

## `src/opengotte/`

Main Python source code.

### `cli/`

Typer CLI commands.

Responsibilities:

- parse command arguments
- load config
- call runtime/provider
- print output

Future commands:

- `gotte chat`
- `gotte ask`
- `gotte edit`
- `gotte fix`
- `gotte review`

### `config.py`

Configuration loading.

Responsibilities:

- TOML config read
- env overrides
- provider/model settings

### `llm/`

Provider-neutral LLM types.

Responsibilities:

- `Message`
- `ChatRequest`
- `ChatResponse`
- provider protocol/interface

### `providers/`

LLM provider adapters.

Responsibilities:

- Ollama adapter
- llama.cpp adapter
- OpenAI adapter
- Groq adapter
- Gemini adapter
- provider factory

Rule:

Agent runtime should not contain provider-specific HTTP code.

### `agents/`

Agent behavior and policies.

Future responsibilities:

- coding agent
- review agent
- planning policy
- final answer policy

### `runtime/`

Agent execution engine.

Future responsibilities:

- session lifecycle
- loop execution
- stop conditions
- tool orchestration

### `tools/`

Agent tools.

Future tools:

- read file
- write file
- search text
- run command
- git diff
- apply patch
- run tests

### `workspace/`

Repo indexing and context building.

Future responsibilities:

- file tree
- ignore rules
- snippets
- symbol index
- context budget

### `memory/`

Session and long-term memory.

Future responsibilities:

- session history
- repo summaries
- user preferences
- SQLite storage

### `events/`

Event logging.

Future responsibilities:

- tool events
- LLM events
- approval events
- session replay

### `plugins/`

Plugin and skill support.

Future responsibilities:

- plugin manifest
- tool registration
- custom instructions
- permissions

### `tui/`

Terminal UI.

Future responsibilities:

- interactive chat
- streaming responses
- diff viewer
- approval prompts

### `models/`

Shared domain models.

Use when a type is shared across multiple modules and does not belong to only one feature.

### `utils/`

Small generic helpers.

Rule:

Do not put business logic here.

## `tests/`

Automated tests.

Expected structure:

```text
tests/
  unit/
  integration/
  fixtures/
```

Initial tests can stay flat. Later split when tests grow.
