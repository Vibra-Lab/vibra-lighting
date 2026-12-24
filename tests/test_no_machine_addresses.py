"""No tracked text file says where a machine of the rig is on its network.

2026-12-24: AGENTS.md keeps addresses out of this public repository, and some
task notes carried them anyway. docs/superpowers/ is held to it too: a dated
plan is as readable as anything else.
"""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ADDRESS = re.compile(
    r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b"
    r"|\b(?:[0-9a-f]{2}:){5}[0-9a-f]{2}\b",
    re.IGNORECASE,
)


def test_the_pattern_sees_an_address():
    host = ".".join(["192", "168", "0", "7"])  # spelled apart: this file is scanned too
    assert ADDRESS.search(f"master={host}")
    assert ADDRESS.search(":".join(["02", "00", "5e", "10", "00", "ff"]))
    assert not ADDRESS.search("127.0.0.1, QLC+ 5.2.2, 10.4.0, 13:40:22")


def test_no_tracked_text_file_carries_one():
    listed = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True
    )
    found = []
    for name in filter(None, listed.stdout.split("\0")):
        path = ROOT / name
        if not path.is_file():  # deleted in the working tree and not yet committed
            continue
        data = path.read_bytes()
        if b"\0" in data:  # a PDF or an image
            continue
        for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
            if ADDRESS.search(line):
                found.append(f"{name}:{number}")
    assert not found, f"machine addresses in {', '.join(found)}"
