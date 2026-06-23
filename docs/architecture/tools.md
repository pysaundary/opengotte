# Tool System

Tools agent ke haath-pair hain. LLM khud file read ya command run nahi kar sakta. Agent tools ke through actual work karta hai.

## Tool Examples

Read-only tools:

- list files
- read file
- search text
- git status
- git diff

Write tools:

- apply patch
- create file
- update file

Execution tools:

- run command
- run tests
- run lint

## Tool Interface

Future interface:

```python
class Tool(Protocol):
    name: str
    description: str

    async def run(self, input: ToolInput) -> ToolResult:
        ...
```

## Tool Input

Tool input should be structured.

Example:

```json
{
  "path": "src/opengotte/cli/app.py",
  "start_line": 1,
  "end_line": 100
}
```

## Tool Result

Tool result should be structured.

Example:

```json
{
  "ok": true,
  "output": "file content here",
  "summary": "Read 100 lines from app.py",
  "metadata": {
    "path": "src/opengotte/cli/app.py"
  }
}
```

## Safety Categories

### Safe Read

Allowed by default.

Examples:

- list files
- read workspace file
- search text

### Workspace Write

Allowed only inside workspace and preferably via patch.

Examples:

- edit source file
- add test file
- update docs

### Command Execution

Allowed with policy.

Examples:

- `pytest`
- `ruff`
- `git status`

Risky commands need approval.

### Destructive

Always approval required.

Examples:

- `rm -rf`
- `git reset --hard`
- deleting files
- force pushing

### Network

Should be controlled.

Examples:

- dependency install
- API calls
- web fetch

## Why Structured Tools Matter

Bad approach:

```text
LLM writes random shell command and we run it blindly.
```

Good approach:

```text
LLM asks for read_file with path.
Runtime validates path.
Tool runs safely.
Result returns structured output.
```

## MVP Tools

First tools to build:

- `list_files`
- `read_file`
- `search_text`
- `run_command`
- `apply_patch`

## Tool Registry

Runtime should maintain registry:

```text
tool name -> tool implementation
```

Benefits:

- plugins can add tools later
- tests can inject fake tools
- permissions can be applied centrally
