"""Tests for the agent stub."""

from __future__ import annotations

from scaffy import __version__
from scaffy.agent import Agent


def test_default_model_is_stub() -> None:
    assert Agent().model == "stub"


def test_run_returns_stub_echo() -> None:
    agent = Agent()
    assert agent.run("hi") == "[stub:stub] echo: hi"


def test_run_uses_custom_model() -> None:
    agent = Agent(model="my-model")
    assert agent.run("hi") == "[stub:my-model] echo: hi"


def test_version_is_set() -> None:
    assert __version__ == "0.1.0"
