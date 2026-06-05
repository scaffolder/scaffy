"""Command-line interface for scaffy."""

from __future__ import annotations

import click

from . import __version__
from ._logging import get_logger
from .agent import Agent

__all__ = ["main", "cli"]

_log = get_logger("scaffy.cli")


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(__version__, prog_name="scaffy")
def cli() -> None:
    """scaffy — a coding-assistant agent that lives in your terminal."""


@cli.command()
def hello() -> None:
    """Print a friendly banner."""
    click.echo(f"Hello from scaffy v{__version__}!")


@cli.command()
@click.argument("prompt")
@click.option(
    "--model",
    default="stub",
    show_default=True,
    help="Model identifier to use. v0.1 only echoes this back.",
)
@click.option(
    "-v",
    "--verbose",
    is_flag=True,
    default=False,
    help="Also log the prompt to stderr.",
)
def run(prompt: str, model: str, verbose: bool) -> None:
    """Send PROMPT to the agent and print the response."""
    if verbose:
        click.echo(f"[verbose] prompt={prompt!r} model={model}", err=True)
    response = Agent(model=model).run(prompt)
    click.echo(response)


def main() -> None:
    """Entry point for the ``scaffy`` console script."""
    cli(standalone_mode=True)
