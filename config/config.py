"""
config/config.py
~~~~~~~~~~~~~~~~
Loads and validates all required environment variables from .env.
Import `settings` anywhere in the project to access typed config values.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Resolve the project root (two levels up from this file: config/ → project root)
_PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load .env from the project root (safe no-op if the file is absent)
load_dotenv(_PROJECT_ROOT / ".env")


def _require(name: str) -> str:
    """Return the value of *name* or raise a clear RuntimeError."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"[config] Required environment variable '{name}' is missing or empty. "
            f"Copy .env.example → .env and fill in all values."
        )
    return value


def _optional(name: str, default: str = "") -> str:
    return os.getenv(name, default)


# ── Validated settings ───────────────────────────────────────────────────────

BASE_URL: str = _require("BASE_URL")

_raw_browser = _require("BROWSER").lower().strip()
if _raw_browser not in {"chrome", "edge"}:
    raise RuntimeError(
        f"[config] BROWSER='{_raw_browser}' is not supported. "
        f"Set BROWSER to 'chrome' or 'edge' in your .env file."
    )
BROWSER: str = _raw_browser

HEADLESS: bool = _optional("HEADLESS", "false").lower() in {"true", "1", "yes"}

# TEST_DATA_FILE may be relative (resolved to project root) or absolute
_raw_data_file = _require("TEST_DATA_FILE")
TEST_DATA_FILE: Path = (
    Path(_raw_data_file)
    if Path(_raw_data_file).is_absolute()
    else _PROJECT_ROOT / _raw_data_file
)

LOGIN_PAGE_TITLE: str = _require("LOGIN_PAGE_TITLE")
HOME_PAGE_TITLE: str = _require("HOME_PAGE_TITLE")
