"""Tests for the Click CLI."""

from __future__ import annotations

from click.testing import CliRunner

from scaffy import __version__
from scaffy.cli import cli


def test_version_option() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.output
    assert "scaffy" in result.output


def test_hello_command() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["hello"])
    assert result.exit_code == 0
    assert "Hello from scaffy" in result.output
    assert __version__ in result.output


def test_run_command_default_model() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["run", "explain this codebase"])
    assert result.exit_code == 0
    assert "[stub:stub] echo: explain this codebase" in result.output


def test_run_command_custom_model() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["run", "hi", "--model", "gpt-x"])
    assert result.exit_code == 0
    assert "[stub:gpt-x] echo: hi" in result.output


def test_run_command_verbose_logs_to_stderr() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["run", "hi", "--verbose"])
    assert result.exit_code == 0
    assert "hi" in result.stderr
    assert "[verbose]" in result.stderr
    assert "[stub:stub] echo: hi" in result.stdout


def test_help_works() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "Usage:" in result.output
    assert "scaffy" in result.output
