"""The agent runtime.

v0.1 is a deterministic stub. The real LLM-backed implementation
will replace :meth:`Agent.run` without changing the public surface
used by the CLI.
"""

from __future__ import annotations

from dataclasses import dataclass

from ._logging import get_logger

__all__ = ["Agent"]

_log = get_logger(__name__)


@dataclass
class Agent:
    """A coding-assistant agent.

    Parameters
    ----------
    model:
        The model identifier to use. In v0.1 this is purely
        informational and is echoed back by :meth:`run`.
    """

    model: str = "stub"

    def run(self, prompt: str) -> str:
        """Run the agent on ``prompt`` and return its response.

        TODO(real-agent): replace this stub with an actual LLM call
        (likely backed by an OpenAI/Anthropic/local client).
        """
        _log.info("agent.run model=%s prompt=%r", self.model, prompt)
        return f"[stub:{self.model}] echo: {prompt}"
