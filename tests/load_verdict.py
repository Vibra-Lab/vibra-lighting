"""What headless QLC+ says about one workspace, in a few words."""

from pathlib import Path

from qlctool.qlcplus_binary import qlcplus_binary
from qlctool.validate_workspace import validate_workspace

# The first thing the widgets build prints. The QML build is known to have
# loaded by a marker of its own, which `validate_workspace` already asks for.
BANNER = "Q Light Controller Plus"

# The widgets build says nothing when it is done, only when something is wrong,
# and between its banner and the workspace it reads every definition and plugin.
# The toolkit's own second is measured on the QML build, after its marker.
WIDGETS_QUIET_SECONDS = 5.0


def load_verdict(path: Path) -> tuple[bool, str]:
    """(it loaded clean, the words for the report).

    `validate_workspace` raises when it cannot run at all: no QLC+ installed, a
    file that is not a program, or a QLC+ whose own settings are damaged or
    would open the rig's outputs. And it takes any last words of a widgets build
    for a clean load, a missing library's included, so those must name QLC+.
    """
    binary = qlcplus_binary()
    name = Path(binary or "").name
    if name.startswith("qlcplus5"):
        # The pinned toolkit starts it as the widgets build, with an option it
        # does not have: it prints its banner, exits, and reads as loaded.
        return False, f"NOT validated: the pinned qlctool cannot drive {name}"
    quiet = {} if name.endswith("-qml") else {"quiet_period": WIDGETS_QUIET_SECONDS}
    try:
        result = validate_workspace(path, binary=binary, **quiet)
    except (OSError, RuntimeError, ValueError) as reason:
        return False, f"NOT validated: {reason}"
    if not result.ok:
        return False, f"QLC+ reported {len(result.errors)} problem(s): {' | '.join(result.errors)}"
    if quiet and BANNER not in result.log:
        said = " | ".join(filter(None, map(str.strip, result.log.splitlines())))
        return False, f"NOT validated: QLC+ did not start, it said: {said}"
    return True, "QLC+ loaded it"
