"""Why the installed qlctool is not the pinned one, or None when it is.

The package version does not follow the tags (v0.2.7 calls itself 0.2.0), so
the answer comes from what pip recorded about the install: PEP 610's
direct_url.json, which an editable or index install leaves without a tag.
"""

import json
from importlib.metadata import distribution

from pinned_toolkit import pinned_toolkit


def toolkit_drift() -> str | None:
    repository, pinned = pinned_toolkit()
    origin = json.loads(distribution("qlctool").read_text("direct_url.json") or "{}")
    installed = origin.get("vcs_info", {}).get("requested_revision")
    if installed == pinned and origin.get("url") == repository:
        return None
    if installed == pinned:
        installed = f"{installed} from another repository"
    return (
        f"qlctool {installed or 'from no tag'} is installed and requirements.txt pins {pinned}: "
        "run `.venv/bin/pip install -r requirements.txt`"
    )
