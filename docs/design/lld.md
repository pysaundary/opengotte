# Low-Level Design

Yeh LLD implementation blueprint hai. Iska matlab yeh nahi ki har module abhi implemented hai.

## Package Layout

```text
src/opengotte/
  cli/            command-line entrypoints
  config.py       app and provider configuration
  agents/         agent policies and task orchestration
  runtime/        agent loop, session state, execution engine
  llm/            provider-neutral LLM request/response types
  providers/      provider adapters
  tools/          file, shell, git, test, search tools
  workspace/      file discovery, indexing, context building
  memory/         session memory and persistent memory
  events/         event schemas and event logger
  plugins/        plugin and skill loading
  tui/            future interactive terminal UI
  models/         shared domain models
  utils/          small utility helpers
```

## Core Domain Types

### Message

Represents one chat message.

Fields:

- `role`: `system | user | assistant | tool`
- `content`: text content

### ChatRequest

Provider-neutral request.

Fields:

- `messages`
- `model`
- `temperature`
- `max_tokens`

### ChatResponse

Provider-neutral response.

Fields:

- `content`
- `model`
- `provider`
- `raw`

## Provider Interface

```python
class LLMProvider(Protocol):
    name: str

    async def chat(self, request: ChatRequest) -> ChatResponse:
        ...
```

Provider adapters must:

- use `ChatRequest`
- return `ChatResponse`
- hide provider-specific request shape
- raise clear errors on HTTP/API failure
- avoid SDK lock-in unless necessary

## Provider Factory

Input:

- `LLMConfig`

Output:

- concrete `LLMProvider`

Expected mapping:

- `ollama` -> Ollama `/api/chat`
- `llama_cpp` -> OpenAI-compatible `/v1/chat/completions`
- `openai` -> OpenAI-compatible `/v1/chat/completions`
- `groq` -> OpenAI-compatible `/openai/v1/chat/completions`
- `gemini` -> Gemini `generateContent`

## Runtime Loop Design

Future runtime classes:

```text
AgentSession
  id
  goal
  config
  state
  event_log

AgentRuntime
  run(goal) -> AgentResult
  step(state) -> AgentStep

AgentStep
  thought_summary
  action
  observation
  status
```

Loop:

```text
while not complete:
  context = workspace_context + memory + latest observations
  response = llm.chat(context)
  action = parse_action(response)
  if action needs approval:
      request approval
  result = tools.execute(action)
  events.append(result)
  update state
```

## Tool Design

Tool interface:

```python
class Tool(Protocol):
    name: str
    description: str

    async def run(self, input: ToolInput) -> ToolResult:
        ...
```

ToolResult fields:

- `ok`
- `output`
- `error`
- `metadata`
- `summary`

Target initial tools:

- `read_file`
- `list_files`
- `search_text`
- `apply_patch`
- `run_command`
- `git_status`
- `run_tests`

## Safety Model

Tool calls should be classified:

- read-only: safe by default
- workspace-write: allowed inside workspace
- network: needs config/approval
- destructive: requires explicit user approval
- outside-workspace write: requires explicit user approval

Examples of destructive actions:

- `rm -rf`
- `git reset --hard`
- deleting user files
- force pushing

## Config Design

Config sources, highest priority first:

1. CLI flags
2. environment variables
3. TOML config file
4. defaults

Important env vars:

- `OPENGOTTE_PROVIDER`
- `OPENGOTTE_MODEL`
- `OPENGOTTE_BASE_URL`
- `OPENGOTTE_API_KEY`
- `OPENAI_API_KEY`
- `GROQ_API_KEY`
- `GEMINI_API_KEY`

## Event Design

Event schema should include:

- `id`
- `timestamp`
- `session_id`
- `type`
- `payload`

Example:

```json
{
  "type": "tool.completed",
  "payload": {
    "tool": "run_command",
    "ok": true,
    "summary": "pytest passed"
  }
}
```

## Testing Strategy

Unit tests:

- config loading
- provider factory
- provider payload building
- tool input validation
- runtime step transitions

Integration tests:

- fake LLM provider
- temporary workspace
- file edit flow
- command execution flow

Manual tests:

- Ollama local chat
- llama.cpp OpenAI-compatible server
- OpenAI/Groq/Gemini API key flow
