# Development Cycle

## Working Style

OpenGotte ko small vertical slices mein build karna hai. Har slice user-visible behavior deliver kare.

Preferred cycle:

```text
design small slice
write/update docs
add tests
implement
run lint/tests
manual smoke test
record decision if architecture changed
```

## Branch/Slice Naming

Use small focused branches:

- `feature/provider-layer`
- `feature/workspace-index`
- `feature/tool-runner`
- `feature/agent-loop`
- `feature/tui-shell`

## Definition Of Done

A change complete tabhi maana jayega jab:

- code path documented ho
- tests added or consciously skipped with reason
- `ruff` clean ho
- `mypy` clean ho for touched modules where practical
- manual command documented ho
- no unrelated files modified ho

## Recommended Commands

```bash
uv sync
uv run ruff check .
uv run mypy src
uv run pytest
```

Manual provider smoke tests:

```bash
uv run gotte providers
uv run gotte chat "hello" --provider ollama --model llama3.2
```

## Milestone Flow

### Milestone 1: Provider And CLI Base

Deliver:

- config loader
- provider abstraction
- Ollama support
- OpenAI-compatible support
- `gotte chat`

### Milestone 2: Workspace Read Tools

Deliver:

- list files
- read file
- search text
- repo summary context

### Milestone 3: Agent Loop

Deliver:

- plan/act/observe loop
- tool result handling
- fake provider tests
- clear final answer behavior

### Milestone 4: File Editing

Deliver:

- patch generation
- patch application
- diff preview
- approval policy

### Milestone 5: Verification

Deliver:

- run tests
- run lint
- summarize failures
- retry loop

### Milestone 6: Memory And Events

Deliver:

- event log
- session persistence
- replay/debug inspect command

### Milestone 7: Plugins/Skills

Deliver:

- plugin manifest
- skill loading
- tool registration
- provider/tool extension points

## Review Checklist

Before merging any agent/runtime change:

- Does this increase unsafe autonomy?
- Can this be tested without real API calls?
- Are provider details leaking into runtime?
- Are workspace writes constrained?
- Is failure mode clear to user?
- Is the model context bounded?
- Does final output tell user what changed and what was verified?

## Documentation Rule

Architecture-changing PRs should update at least one:

- HLD
- LLD
- provider docs
- ADR
- roadmap

## ADR Rule

Create an ADR when:

- choosing provider abstraction
- changing tool safety policy
- changing memory storage
- changing runtime loop design
- adding a plugin system contract
- replacing CLI/TUI architecture
