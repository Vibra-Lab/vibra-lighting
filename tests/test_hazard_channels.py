"""No look puts a lamp out or resets a head, and no fader opens a smoke pump.

2026-12-24, from reading the shows, not from a bad night: 100-105 on a 7R's
channel 16 kills its 230 W lamp mid-show, and nothing would have noticed a scene
that wrote it. A pump on a fader is a tank emptying for as long as nobody pulls
the fader down; the pumps belong to the timer and to the held buttons.
"""

import pytest
from hazard_writes import hazard_writes
from lxml import etree
from qlctool.fixture_library import FixtureLibrary
from qlctool.iter_local import iter_local
from qlctool.workspace import Workspace
from rig_root import RIG_ROOT

WORKSPACES = ["Vibra.qxw", "Vibra-beats.qxw", "Vibra-split.qxw"]
BEAM, AF150, SPRAY_FOG = 20, 17, 29


def load(name: str) -> Workspace:
    return Workspace.load(RIG_ROOT / "QLC+ Setups" / name)


def level_fader(workspace: Workspace) -> etree._Element:
    return next(
        level
        for slider in iter_local(workspace.root, "Slider")
        for level in iter_local(slider, "Level")
        if len(level)
    )


@pytest.mark.parametrize("name", WORKSPACES)
def test_the_shipped_shows_touch_none(name):
    assert hazard_writes(load(name), FixtureLibrary.load()) == []


def test_a_scene_that_puts_a_lamp_out_is_seen():
    workspace = load("Vibra.qxw")
    written = next(
        w for w in iter_local(workspace.root, "FixtureVal") if w.attrib["ID"] == str(BEAM) and w.text
    )
    written.text += ",15,103"
    (offence,) = hazard_writes(workspace, FixtureLibrary.load())
    assert "writes 103" in offence and "channel 16" in offence


@pytest.mark.parametrize("fixture, channel", [(AF150, 0), (SPRAY_FOG, 0), (BEAM, 15)])
def test_a_fader_on_a_pump_or_a_lamp_is_seen(fixture, channel):
    workspace = load("Vibra.qxw")
    level = level_fader(workspace)
    etree.SubElement(level, level[0].tag, Fixture=str(fixture)).text = str(channel)
    (offence,) = hazard_writes(workspace, FixtureLibrary.load())
    assert offence.startswith("fader ") and offence.endswith(f"channel {channel + 1}")
