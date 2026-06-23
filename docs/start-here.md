# Start Here

Yeh document simple language mein batata hai ki OpenGotte kaise build hoga.

## Abhi Project Kya Hai?

Abhi OpenGotte ek starting repo hai. Ismein final AI coding agent nahi bana hai.

Current stage:

- project ka Python package scaffold hai
- folders create hain
- docs se architecture decide ho raha hai
- next step provider layer, workspace tools, aur agent loop banana hai

## Hum Kya Banana Chahte Hain?

Ek CLI/TUI coding assistant:

```text
user: is bug ko fix kar
assistant:
  repo dekhe
  files search kare
  code samjhe
  plan banaye
  file edit kare
  test run kare
  final summary de
```

## Important Terms

HLD:

High-Level Design. Ismein big picture hoti hai: kaunse major modules honge aur woh ek dusre se kaise baat karenge.

LLD:

Low-Level Design. Ismein implementation-level details hoti hain: classes, functions, data models, interfaces.

Provider:

LLM service jahan se AI response aata hai. Example: Ollama, OpenAI, Gemini, Groq.

Tool:

Agent ka action. Example: file read karna, command run karna, patch apply karna.

Agent Loop:

Repeated process:

```text
socho -> action lo -> result dekho -> next action lo -> complete karo
```

## Build Order

Recommended order:

1. CLI basic commands
2. config system
3. LLM provider layer
4. workspace read tools
5. agent loop
6. file editing
7. test/lint verification
8. event log and memory
9. TUI
10. plugins/skills

## First Useful Version

MVP ka matlab minimum useful version.

MVP mein yeh hona chahiye:

- `gotte chat "hello"` works
- provider switch ho sake
- current repo ke files list/read/search ho sake
- assistant repo ke context ke saath answer de sake

MVP mein yeh zaroori nahi:

- autonomous file edit
- long-term memory
- full TUI
- complex plugin system

## Daily Development Flow

Har feature ke liye:

```text
docs update
test add
code implement
ruff run
pytest run
manual smoke test
```

Example:

```bash
uv run ruff check .
uv run pytest
uv run gotte providers
```

## What To Read Next

1. [Glossary](glossary.md)
2. [Product Requirements](requirements.md)
3. [Repository Structure](repo-structure.md)
4. [High-Level Design](architecture/hld.md)
5. [Roadmap](roadmap.md)
