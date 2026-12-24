"""A shutter that strobes says which of its values leave the light on.

2026-12-24: the IOWA70's 240-255 is "Light on". Taking its wrong lamp preset off
left nothing saying so, and `value_shuts` read it as a closed shutter: a flash
writing 240 was reported as putting the head out.
"""

import pytest
from qlctool.capabilities_of import capabilities_of
from qlctool.checks.value_shuts import value_shuts
from qlctool.fixture_library import FixtureLibrary
from qlctool.strobe_range import strobe_range
from qlctool.workspace import Workspace
from rig_root import RIG_ROOT

SHOWS = ["Pantera.qxw", "Vibra.qxw", "Vibra-split.qxw"]


@pytest.mark.parametrize("name", SHOWS)
def test_every_strobing_shutter_has_a_value_that_stays_open(name):
    workspace = Workspace.load(RIG_ROOT / "QLC+ Setups" / name)
    asked, never_open = set(), set()
    for capability in capabilities_of(workspace.root, FixtureLibrary.load()):
        for offset, ranges in enumerate(capability.capabilities_by_offset):
            strobing = strobe_range(ranges) if ranges else None
            if strobing is None:
                continue
            channel = f"{capability.fixture.model} channel {offset + 1}"
            asked.add(channel)
            steady = set(range(256)) - set(range(strobing.minimum, strobing.maximum + 1))
            if steady and all(value_shuts(capability, offset, value) for value in steady):
                never_open.add(channel)
    assert asked, f"no strobing shutter in {name}"
    assert never_open == set()
