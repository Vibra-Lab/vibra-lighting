"""The operator's manual describes the console and the pad that ship.

2026-12-24: the manual still sent key C to a beam-wheel button removed in
September, left out the keys of the vertical smoke and of APAGON, and had the
two smoke pads swapped. Somebody at the venue reads these tables to know what a
press does, so they are compared with the shipped files.
"""

import pytest
from console_keys import console_keys
from manual_keys import manual_keys
from manual_pads import manual_pads
from rig_root import RIG_ROOT
from shipped_pads import shipped_pads

SETUPS = RIG_ROOT / "QLC+ Setups"
MANUAL = (RIG_ROOT / "docs" / "show-operation.md").read_text(encoding="utf-8")
BANK_KEYS = "1234567890"  # one row in the manual: every group's bank answers to them
FREE = "*(libre)*"


@pytest.mark.parametrize("workspace", ["Vibra.qxw", "Vibra-split.qxw", "Vibra-beats.qxw"])
def test_the_key_table_is_the_consoles(workspace):
    shipped = console_keys(SETUPS / workspace)
    banks = {key: shipped.pop(key) for key in BANK_KEYS}
    assert all(pages == {"page 3"} for _, pages in banks.values())
    documented = manual_keys(MANUAL)
    if workspace == "Vibra-beats.qxw":  # it runs on the beat: no dial to tap
        del documented["M"]
    assert documented == shipped


def test_the_pad_grids_are_the_shipped_bindings():
    shipped = {
        pad: name.casefold() or FREE
        for pad, name in shipped_pads(SETUPS / "Vibra.pads.json").items()
    }
    assert {pad: name.casefold() for pad, name in manual_pads(MANUAL).items()} == shipped
