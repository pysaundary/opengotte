# Agent Loop

Agent loop OpenGotte ka core hoga. Yeh wahi system hai jo assistant ko simple chatbot se coding agent banata hai.

## Simple Explanation

Chatbot sirf answer deta hai.

Agent action bhi leta hai:

```text
User: test failure fix karo
Agent:
  pytest run karta hai
  error padhta hai
  file search karta hai
  code edit karta hai
  pytest dobara run karta hai
  final summary deta hai
```

## Loop Shape

```text
1. Goal receive karo
2. Workspace context collect karo
3. LLM se next action pucho
4. Action validate karo
5. Tool run karo
6. Result observe karo
7. State update karo
8. Repeat until complete
```

## State Machine

```text
START
  -> COLLECT_CONTEXT
  -> THINK
  -> ACT
  -> OBSERVE
  -> VERIFY
  -> DONE

Any state
  -> BLOCKED
  -> FAILED
```

## Agent State

Agent state should track:

- user goal
- selected provider/model
- messages sent to LLM
- tool calls
- observations
- edited files
- verification commands
- remaining budget
- current status

## Action Types

Initial action types:

- `respond`: user ko answer do
- `read_file`: file content read karo
- `search_text`: repo mein search karo
- `run_command`: shell command run karo
- `apply_patch`: file edit karo
- `ask_user`: clarification/approval lo

## Stop Conditions

Agent ko stop karna chahiye when:

- task complete
- user input required
- too many failed attempts
- budget exceeded
- unsafe action blocked
- model output invalid repeatedly

## Verification

Coding tasks mein final se pehle verification try karna chahiye:

- tests
- lint
- type checks
- targeted command

If verification cannot run:

- final answer mein clearly mention karo

## MVP Agent

MVP agent simple ho sakta hai:

```text
goal
  -> ask LLM for plan
  -> run only read/search tools
  -> answer
```

Next version:

```text
goal
  -> read/search
  -> propose patch
  -> apply patch
  -> run tests
  -> final
```
