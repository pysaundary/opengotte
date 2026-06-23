# Product Requirements

## Product Name

OpenGotte

## One-Line Goal

Terminal se chalne wala AI coding assistant jo local ya hosted LLM use karke repo samjhe, code edit kare, aur verification run kare.

## Current Reality

Abhi product complete nahi hai. Repo early scaffold stage mein hai.

Current focus:

- architecture decide karna
- provider abstraction banana
- CLI base banana
- workspace tools banana

## Target Users

- developer jo terminal se coding karta hai
- local model use karna chahta hai
- OpenAI/Groq/Gemini fallback bhi chahta hai
- repo-level task automate karna chahta hai

## Core User Stories

### Chat With Model

As a user, mujhe CLI se model ko prompt bhejna hai.

Acceptance:

- command: `gotte chat "hello"`
- provider config se select ho
- model response terminal mein print ho

### Ask About Repo

As a user, mujhe repo ke baare mein sawal puchna hai.

Acceptance:

- command: `gotte ask "project ka structure explain karo"`
- assistant files list/search/read kare
- answer repo context ke basis par de

### Fix Bug

As a user, mujhe bug fix karwana hai.

Acceptance:

- assistant relevant files inspect kare
- patch propose kare
- user approval ke baad edit kare
- tests run kare
- summary de

### Review Code

As a user, mujhe code review chahiye.

Acceptance:

- assistant changed files dekhe
- bugs/risks list kare
- file references de
- unnecessary praise avoid kare

### Run Verification

As a user, mujhe tests/lint run karwana hai.

Acceptance:

- project ke commands detect kare
- `pytest`, `ruff`, `mypy` run kare where applicable
- failures summarize kare

## Functional Requirements

Provider system:

- Ollama support
- llama.cpp support
- OpenAI support
- Groq support
- Gemini support
- provider config via TOML/env/CLI

Workspace system:

- file list
- file read
- text search
- ignore large/binary files
- `.gitignore` respect

Tool system:

- safe read tools
- controlled write tools
- shell command runner
- git status/diff helpers
- test/lint runner

Agent system:

- plan/action/observe loop
- tool result history
- final answer generation
- stop conditions
- error recovery

Safety:

- destructive command approval
- outside-workspace write approval
- clear command display before risky actions
- event log for audit

## Non-Functional Requirements

Reliability:

- provider errors clear hone chahiye
- network failure crash na kare
- malformed model output handle ho

Performance:

- large repos mein full repo blindly prompt mein na bheje
- context selection bounded ho

Maintainability:

- modules decoupled rahein
- provider details runtime mein leak na hon
- tests fake providers ke saath run ho sake

Security:

- API keys logs mein print na hon
- secrets files avoid kare
- destructive actions by default blocked/approved hon

## Non-Goals For Now

- VS Code extension
- web app
- multi-user backend
- autonomous background agent
- internet browsing by default
- complex plugin marketplace

## MVP Checklist

- `gotte version`
- `gotte providers`
- `gotte chat`
- config/env support
- one local provider working
- one hosted provider working
- basic workspace list/read/search
- fake provider tests
- docs updated
