"""What headless QLC+ says about one workspace, in a few words."""

from pathlib import Path

from qlctool.validate_workspace import validate_workspace


def load_verdict(path: Path) -> tuple[bool, str]:
    """(it loaded clean, the words for the report).

    `validate_workspace` raises when it cannot run at all: no QLC+ installed, or
    one whose own settings would open the rig's outputs.
    """
    try:
        result = validate_workspace(path)
    except (FileNotFoundError, RuntimeError) as reason:
        return False, f"NOT validated: {reason}"
    if result.ok:
        return True, "QLC+ loaded it"
    return False, f"QLC+ reported {len(result.errors)} problem(s)"
