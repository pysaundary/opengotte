# Glossary

## Agent

Agent woh part hai jo user ke goal ko complete karne ke liye steps leta hai. Yeh LLM se help leta hai aur tools run karta hai.

Example:

```text
Goal: failing test fix karo
Agent:
  test run karega
  failure read karega
  file search karega
  patch apply karega
  test dobara run karega
```

## LLM

Large Language Model. AI model jo text/code samajh aur generate kar sakta hai.

Examples:

- GPT
- Gemini
- Llama
- Qwen
- DeepSeek

## Provider

Provider woh service/server hai jisse LLM response milta hai.

Examples:

- Ollama: local machine par model chalata hai
- llama.cpp: local server for GGUF models
- OpenAI: hosted API
- Groq: hosted API, fast inference
- Gemini: Google hosted API

## Prompt

LLM ko diya gaya input.

Example:

```text
You are a coding assistant. Fix the failing tests.
```

## Context

LLM ko task solve karne ke liye diya gaya relevant data.

Examples:

- user ka instruction
- file snippets
- command output
- previous tool results
- repo summary

## Tool

Agent ka callable action.

Examples:

- `read_file`
- `search_text`
- `run_command`
- `apply_patch`
- `git_status`

## Tool Result

Tool run hone ke baad output.

Example:

```text
tool: run_command
command: pytest
result: failed
summary: test_user_login failed because token is None
```

## Agent Loop

Agent repeatedly decision leta hai:

```text
think -> act -> observe -> think again
```

## HLD

High-Level Design. Big-picture architecture.

It answers:

- system mein kaunse major parts hain?
- data flow kya hai?
- user request kaise process hoti hai?
- big constraints kya hain?

## LLD

Low-Level Design. Implementation-level plan.

It answers:

- kaunse classes/functions honge?
- input/output schema kya hoga?
- errors kaise handle honge?
- tests kaise likhenge?

## ADR

Architecture Decision Record. Jab koi important technical decision lete hain, uska short record.

Example:

```text
Decision: provider-agnostic LLM layer use karenge
Reason: future mein provider change easy rahe
```

## MVP

Minimum Viable Product. Sabse chhota version jo actually useful ho.

OpenGotte MVP:

- provider select ho
- model se chat ho
- repo read/search ho
- basic answer mile

## TUI

Terminal User Interface. Terminal ke andar interactive UI.

Example:

- left side files
- right side assistant response
- bottom mein command output

## Sandbox

Safety boundary. Agent ko kya read/write/run karne ki permission hai.

Example:

- workspace ke andar file edit allowed
- `/home` ke bahar delete not allowed without approval

## Approval

User se permission lena before risky action.

Example:

```text
Agent wants to run: rm -rf build/
Ask user first.
```
