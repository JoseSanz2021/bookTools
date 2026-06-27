from __future__ import annotations

import typer
from rich.console import Console

from book_tools import __version__

app = typer.Typer(
    name="book-tools",
    help="Local-first tools for ebook, audiobook, and videobook production.",
    no_args_is_help=True,
)
console = Console()


def version_callback(value: bool) -> None:
    if value:
        console.print(f"book-tools {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        callback=version_callback,
        is_eager=True,
        help="Show the installed version and exit.",
    ),
) -> None:
    """Run Book Tools commands."""
