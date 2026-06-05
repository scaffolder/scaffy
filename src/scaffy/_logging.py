"""Logging configuration for scaffy."""

from __future__ import annotations

import logging
import os

__all__ = ["get_logger", "LOG_LEVEL_ENV"]


LOG_LEVEL_ENV = "SCAFFY_LOG"

_LEVELS: dict[str, int] = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
}

_configured = False


def _configure_root() -> None:
    global _configured
    if _configured:
        return

    level_name = os.environ.get(LOG_LEVEL_ENV, "WARNING").upper()
    level = _LEVELS.get(level_name, logging.WARNING)

    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"))

    root = logging.getLogger("scaffy")
    root.setLevel(level)
    root.addHandler(handler)
    root.propagate = False
    _configured = True


def get_logger(name: str) -> logging.Logger:
    """Return a logger under the ``scaffy`` namespace, configured lazily."""
    if not name.startswith("scaffy"):
        name = f"scaffy.{name}"
    _configure_root()
    return logging.getLogger(name)
