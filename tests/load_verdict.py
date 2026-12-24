"""What headless QLC+ says about one workspace, in a few words."""

from pathlib import Path

from qlctool.qlcplus_binary import qlcplus_binary
from qlctool.validate_workspace import validate_workspace

# The first thing the widgets build prints. The QML build is known to have
# loaded by a marker of its own, which `validate_workspace` already asks for.
_BANNER = "Q Light Controller Plus"


def load_verdict(path: Path) -> tuple[bool, str]:
    """(it loaded clean, the words for the report).

    `validate_workspace` raises when it cannot run at all: no QLC+ installed, a
    file that is not a program, or a QLC+ whose own settings would open the
    rig's outputs. And it takes any last words of a widgets build for a clean
    load, a missing library's included, so those must at least name QLC+.
    """
    binary = qlcplus_binary()
    try:
        result = validate_workspace(path, binary=binary)
    except (OSError, RuntimeError) as reason:
        return False, f"NOT validated: {reason}"
    if not result.ok:
        return False, f"QLC+ reported {len(result.errors)} problem(s): {' | '.join(result.errors)}"
    if not Path(binary or "").name.endswith("-qml") and _BANNER not in result.log:
        said = next(filter(None, map(str.strip, result.log.splitlines())), "nothing")
        return False, f"NOT validated: QLC+ did not start, it said: {said}"
    return True, "QLC+ loaded it"
