"""No tracked text file says where a machine is, or how to reach a person.

2026-12-24: AGENTS.md keeps addresses out of this public repository, and some
task notes carried them anyway. The first version of this test missed the ones
QLC+ writes in hexadecimal, host names, home folders and mailboxes.
docs/superpowers/ is held to it too: a dated plan is as readable as anything.
"""

import subprocess
from pathlib import Path

import pytest
from private_details import private_details

ROOT = Path(__file__).resolve().parents[1]

# These three ship the name QLC+ gave itself. Their bytes change only when the
# owner accepts it (test_vibra_byte_identity.py), so this waits for that.
WAITING = {f"QLC+ Setups/{show}.qxw:12" for show in ("Vibra", "Vibra-beats", "Vibra-split")}


# Spelled apart: this file is scanned too.
@pytest.mark.parametrize(
    "parts, kind",
    [
        (("192", ".168.0.7"), "address"),
        (("master=10", ".0.0.7"), "address"),
        (("169", ".254.3.4"), "address"),
        (("100", ".101.3.4"), "address"),
        (("02:00:5e:", "10:00:ff"), "address"),
        (("02-00-5E-", "10-00-FF"), "address"),
        (('Name="QLC+', '_0A000007"'), "address"),
        (("ssh some-mac", ".local"), "host name"),
        (("cd /Users", "/somebody/p"), "home folder"),
        (("somebody", "@example.com"), "e-mail address"),
    ],
)
def test_a_private_detail_is_seen(parts, kind):
    assert private_details("".join(parts)) == [kind]


@pytest.mark.parametrize(
    "line",
    [
        "127.0.0.1, QLC+ 5.2.2, 10.4.0, 13:40:22",
        "git@github.com:spectalive/qlctool.git",
        "~/Library/Application Support/QLC+/Fixtures",
        "/root/.local/bin/tool",
        'Name="QLC+"',
    ],
)
def test_an_ordinary_line_is_left_alone(line):
    assert private_details(line) == []


def test_no_tracked_text_file_carries_one():
    listed = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True
    )
    found = {}
    for name in filter(None, listed.stdout.split("\0")):
        path = ROOT / name
        if not path.is_file():  # deleted in the working tree and not yet committed
            continue
        data = path.read_bytes()
        if b"\0" in data:  # a PDF or an image
            continue
        for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
            if kinds := private_details(line):
                found[f"{name}:{number}"] = kinds
    new = {where: kinds for where, kinds in found.items() if where not in WAITING}
    assert not new, f"private details in this public repository: {new}"
    assert set(found) == WAITING, "cleaned: take it out of WAITING"
