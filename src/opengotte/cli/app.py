from pathlib import Path

import anyio
import typer
from prompt_toolkit import prompt
from rich.console import Console

from opengotte.cli.banner import show_banner
from opengotte.config import load_config
from opengotte.llm.types import ChatRequest, Message
from opengotte.providers import build_provider, supported_providers

app = typer.Typer(help="OpenGotte AI Coding Assistant")
console = Console()


@app.command()
def version() -> None:
    console.print("OpenGotte v0.1.0")


@app.command("providers")
def list_providers() -> None:
    for provider in supported_providers():
        console.print(provider)


@app.command()
def chat(
    prompt_text: str = typer.Argument(...),
    config: Path | None = typer.Option(None, "--config", "-c"),
    provider: str | None = typer.Option(None, "--provider", "-p"),
    model: str | None = typer.Option(None, "--model", "-m"),
    system: str | None = typer.Option(None, "--system", "-s"),
) -> None:
    app_config = load_config(config)

    llm_config = app_config.llm

    if provider:
        llm_config = llm_config.model_copy(update={"provider": provider})

    if model:
        llm_config = llm_config.model_copy(update={"model": model})

    messages = []

    if system:
        messages.append(Message(role="system", content=system))

    messages.append(Message(role="user", content=prompt_text))

    request = ChatRequest(
        messages=messages,
        temperature=llm_config.temperature,
        max_tokens=llm_config.max_tokens,
    )

    response = anyio.run(
        build_provider(llm_config).chat,
        request,
    )

    console.print(response.content)


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context) -> None:
    if ctx.invoked_subcommand is not None:
        return

    show_banner()

    while True:
        user_input = prompt("⚡ gotte > ")

        if user_input.lower() in {"exit", "/exit"}:
            break

        console.print(
            f"[bold green]You said:[/bold green] {user_input}"
        )


if __name__ == "__main__":
    app()