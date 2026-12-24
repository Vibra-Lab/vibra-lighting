"""The qlctool release `requirements.txt` pins."""

import re
from pathlib import Path

REQUIREMENTS = Path(__file__).resolve().parents[1] / "requirements.txt"


def pinned_toolkit_tag() -> str:
    match = re.search(
        r"^qlctool\b.*\.git@(\S+)", REQUIREMENTS.read_text(encoding="utf-8"), re.MULTILINE
    )
    if match is None:
        raise ValueError(f"{REQUIREMENTS.name} pins no qlctool tag")
    return match[1]
