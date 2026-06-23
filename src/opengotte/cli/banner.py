from pathlib import Path

from rich.console import Console
from rich.panel import Panel
import subprocess


console = Console()


def show_banner() -> None:
    console.clear()
    subprocess.run(["clear"])

    logo = r"""
 /$$   /$$ /$$   /$$ /$$   /$$ /$$       /$$$$$$$$        /$$$$$$   /$$$$$$  /$$$$$$$$ /$$$$$$$$ /$$$$$$$$
| $$  /$$/| $$  | $$| $$  | $$| $$      | $$_____/       /$$__  $$ /$$__  $$|__  $$__/|__  $$__/| $$_____/
| $$ /$$/ | $$  | $$| $$  | $$| $$      | $$            | $$  \__/| $$  \ $$   | $$      | $$   | $$
| $$$$$/  | $$$$$$$$| $$  | $$| $$      | $$$$$         | $$ /$$$$| $$  | $$   | $$      | $$   | $$$$$
| $$  $$  | $$__  $$| $$  | $$| $$      | $$__/         | $$|_  $$| $$  | $$   | $$      | $$   | $$__/
| $$\  $$ | $$  | $$| $$  | $$| $$      | $$            | $$  \ $$| $$  | $$   | $$      | $$   | $$
| $$ \  $$| $$  | $$|  $$$$$$/| $$$$$$$$| $$$$$$$$      |  $$$$$$/|  $$$$$$/   | $$      | $$   | $$$$$$$$
|__/  \__/|__/  |__/ \______/ |________/|________/       \______/  \______/    |__/      |__/   |________/
"""

    content = f"""
[bold green]{logo}[/bold green]

[bold red]
XXXXX    XXXXX           OpenGotte
X     X  X     X         ──────────
X       XX       X
X     X  X     X         Tu bas gotte khujla,
 XXXXXXX XXXXXXX         baaki main kar dunga.
     X  X
     X   XXXXX           — Alsiprani
     XXXXXXXX
[/bold red]

[bold yellow]Runtime[/bold yellow]   : [white]uvloop[/white]
[bold sky_blue1]Version[/bold sky_blue1]   : [plum1]v0.1.0[/plum1]
[bold deep_pink1]Workspace[/bold deep_pink1] : [bright_magenta]{Path.cwd().name}[/bright_magenta]
[bold orange3]Workspace[/bold orange3] :[gold1] /help , /models abe /help likh ke dekh liyo bs gotte mat khujla [/gold1]
""".strip()

    console.print(
        Panel(
            content,
            title="[bold bright_green]🚀 OpenGotte[/bold bright_green]",
            border_style="bright_blue",
            padding=(0, 1),
            expand=False,
        )
    )