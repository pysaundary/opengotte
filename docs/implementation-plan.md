# Implementation Plan

Yeh practical coding order hai. Agar confusion ho ki next kya banana hai, is file ko follow karo.

## Stage 0: Repo Hygiene

Goal: project import/run/test ho.

Tasks:

- valid Python package filenames
- `gotte version` works
- `uv run pytest` works
- `uv run ruff check .` works
- docs index exists

Done when:

- local commands fail nahi karte
- project ka structure clear hai

## Stage 1: Provider Layer

Goal: model se response aa sake.

Files:

- `src/opengotte/config.py`
- `src/opengotte/llm/`
- `src/opengotte/providers/`
- `src/opengotte/cli/app.py`

Tasks:

- `Message`, `ChatRequest`, `ChatResponse`
- provider protocol
- Ollama adapter
- OpenAI-compatible adapter
- Gemini adapter
- provider factory
- `gotte providers`
- `gotte chat`

Tests:

- config loading
- env override
- provider factory
- no real API call in unit tests

Done when:

```bash
uv run gotte providers
uv run gotte chat "hello" --provider ollama --model llama3.2
```

## Stage 2: Workspace Read Tools

Goal: assistant repo inspect kar sake.

Files:

- `src/opengotte/workspace/`
- `src/opengotte/tools/`

Tasks:

- file discovery
- ignore rules
- file read
- text search
- binary/large file skip

Suggested classes:

```text
Workspace
FileSearchTool
ReadFileTool
ListFilesTool
```

Tests:

- temporary workspace
- ignored files skipped
- search returns matching paths/lines

Done when:

```bash
gotte ask "repo ka structure explain karo"
```

can inspect files before answering.

## Stage 3: Tool Registry

Goal: runtime tools ko naam se call kar sake.

Files:

- `src/opengotte/tools/registry.py`
- `src/opengotte/tools/types.py`

Tasks:

- `Tool` protocol
- `ToolInput`
- `ToolResult`
- registry mapping
- permission category

Tests:

- register tool
- missing tool error
- result schema

## Stage 4: Agent Runtime

Goal: assistant one-step se multi-step agent ban sake.

Files:

- `src/opengotte/runtime/`
- `src/opengotte/agents/`
- `src/opengotte/events/`

Tasks:

- session state
- prompt builder
- action parser
- loop runner
- stop conditions
- event recording

MVP action format:

```json
{
  "action": "read_file",
  "input": {
    "path": "README.md"
  }
}
```

Tests:

- fake provider returns action
- fake tool returns result
- runtime loops to final response

## Stage 5: File Editing

Goal: assistant patch apply kar sake.

Files:

- `src/opengotte/tools/apply_patch.py`
- `src/opengotte/workspace/files.py`

Tasks:

- patch validation
- workspace boundary check
- dry-run diff
- apply patch
- changed file summary

Tests:

- patch applies
- outside workspace blocked
- invalid patch returns clear error

## Stage 6: Command Runner

Goal: tests/lint run ho sake.

Files:

- `src/opengotte/tools/command.py`
- `src/opengotte/tools/policy.py`

Tasks:

- command execution
- timeout
- stdout/stderr capture
- approval categories
- safe command allowlist

Tests:

- safe command runs
- timeout handled
- destructive command blocked

## Stage 7: Verification Agent

Goal: code edit ke baad verify ho.

Tasks:

- project command detection
- pytest runner
- ruff runner
- mypy runner
- failure summarizer

Done when:

```text
agent edits file
agent runs relevant test
agent reports pass/fail
```

## Stage 8: Memory And Events

Goal: sessions debug/replay ho sake.

Tasks:

- JSONL event log first
- SQLite later
- session id
- event query command

Events:

- `session.started`
- `llm.requested`
- `tool.called`
- `tool.completed`
- `file.changed`
- `session.completed`

## Stage 9: TUI

Goal: interactive terminal experience.

Tasks:

- streaming output
- approval prompts
- diff viewer
- command output panel

Possible library:

- `prompt-toolkit`
- `rich`
- later maybe `textual`

## Stage 10: Plugins/Skills

Goal: external capabilities add ho sake.

Tasks:

- plugin manifest
- plugin discovery
- tool registration
- skill instruction loading
- permission declaration

## Golden Rule

Har stage ke end mein:

```bash
uv run ruff check .
uv run mypy src
uv run pytest
```

Agar command run nahi kar sakte, docs/final summary mein reason mention karo.
