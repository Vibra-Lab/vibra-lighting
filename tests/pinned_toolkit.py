"""The qlctool release `requirements.txt` pins, and where it comes from."""

import re
from pathlib import Path

REQUIREMENTS = Path(__file__).resolve().parents[1] / "requirements.txt"


def pinned_toolkit() -> tuple[str, str]:
    """(repository address, tag)."""
    match = re.search(
        r"^qlctool\b.*git\+(\S+\.git)@(\S+)", REQUIREMENTS.read_text(encoding="utf-8"), re.MULTILINE
    )
    if match is None:
        raise ValueError(f"{REQUIREMENTS.name} pins no qlctool tag")
    return match[1], match[2]
