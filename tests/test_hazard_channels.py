"""No look puts a lamp out or resets a head, and no fader opens a smoke pump.

2026-12-24, from reading the shows, not from a bad night: 100-105 on a 7R's
channel 16 kills its 230 W lamp mid-show, and nothing would have noticed a scene
that wrote it. A pump on a fader is a tank emptying for as long as nobody pulls
the fader down; the pumps belong to the timer and to the held buttons.
"""

import pytest
from hazard_writes import hazard_writes
from lxml import etree
from qlctool.fixture_library import SYSTEM_FIXTURES, FixtureLibrary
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


@pytest.mark.parametrize("tag, value", [("Mode", "16-channel"), ("Model", "Another 7R")])
def test_a_head_nobody_can_read_is_not_called_safe(tag, value):
    workspace = load("Vibra.qxw")
    head = next(f for f in iter_local(workspace.root, "Fixture") if len(f) and f[3].text == str(BEAM))
    next(iter_local(head, tag)).text = value
    with pytest.raises(AssertionError, match="no definition for"):
        hazard_writes(workspace, FixtureLibrary.load())


@pytest.mark.parametrize("fixture, channel", [(AF150, 0), (BEAM, 15)])
def test_a_channel_group_on_a_pump_or_a_lamp_is_seen(fixture, channel):
    workspace = load("Vibra.qxw")
    next(iter_local(workspace.root, "ChannelsGroup")).text += f",{fixture},{channel}"
    (offence,) = hazard_writes(workspace, FixtureLibrary.load())
    assert offence.startswith("channel group ")


def test_an_audio_bar_on_a_pump_is_seen():
    workspace = load("Vibra.qxw")
    bar = next(iter_local(workspace.root, "SpectrumBar"))
    etree.SubElement(bar, bar.tag.replace("SpectrumBar", "DMXChannels")).text = f"{AF150},0"
    (offence,) = hazard_writes(workspace, FixtureLibrary.load())
    assert offence.startswith("audio bar ")


def smoke_scene(workspace: Workspace) -> str:
    return next(
        function.attrib["ID"]
        for function in iter_local(workspace.root, "Function")
        for written in iter_local(function, "FixtureVal")
        if written.attrib["ID"] == str(AF150) and written.text == "0,255"
    )


def playback(workspace: Workspace, function_id: str) -> None:
    next(iter_local(workspace.root, "Playback"))[0].text = function_id


def adjust(workspace: Workspace, function_id: str) -> None:
    old = next(iter_local(workspace.root, "Playback"))
    tag = old.tag.replace("Playback", "Adjust")
    old.getparent().replace(old, etree.Element(tag, Attribute="0", Function=function_id))


def bar_function(workspace: Workspace, function_id: str) -> None:
    bar = next(iter_local(workspace.root, "SpectrumBar"))
    del bar.attrib["WidgetID"]
    bar.set("Type", "2")
    bar.set("FunctionID", function_id)


def bar_button(workspace: Workspace, function_id: str) -> None:
    button = next(
        button
        for button in iter_local(workspace.root, "Button")
        for function in iter_local(button, "Function")
        if function.get("ID") == function_id
    )
    next(iter_local(workspace.root, "SpectrumBar")).set("WidgetID", button.attrib["ID"])


def bar_cue_list(workspace: Workspace, function_id: str) -> None:
    bar = next(iter_local(workspace.root, "SpectrumBar"))
    cues = etree.SubElement(bar.getparent(), bar.tag.replace("SpectrumBar", "CueList"), ID="9999")
    etree.SubElement(cues, bar.tag.replace("SpectrumBar", "Chaser")).text = function_id
    bar.set("WidgetID", "9999")


@pytest.mark.parametrize("play", [playback, adjust, bar_function, bar_button, bar_cue_list])
def test_a_fader_or_a_bar_that_plays_the_smoke_is_seen(play):
    workspace = load("Vibra.qxw")
    play(workspace, smoke_scene(workspace))
    offences = hazard_writes(workspace, FixtureLibrary.load())
    assert offences and all(" plays " in offence for offence in offences)


def test_a_scene_that_leaves_the_lamp_and_the_pump_at_zero_is_safe():
    workspace = load("Vibra.qxw")
    smoke = smoke_scene(workspace)
    playback(workspace, smoke)
    for written in iter_local(workspace.root, "FixtureVal"):
        if written.attrib["ID"] == str(BEAM) and written.text:
            written.text += ",15,0"
    for function in iter_local(workspace.root, "Function"):
        if function.get("ID") == smoke:
            for written in iter_local(function, "FixtureVal"):
                written.text = "0,0"
    assert hazard_writes(workspace, FixtureLibrary.load()) == []


def test_a_sequence_is_not_called_safe():
    workspace = load("Vibra.qxw")
    next(iter_local(workspace.root, "Function")).set("Type", "Sequence")
    assert any("Sequence" in o for o in hazard_writes(workspace, FixtureLibrary.load()))


@pytest.mark.parametrize(
    "model, old, new, fixture, channel",
    [
        ("Generic Smoke", "<Type>Smoke", "<Type>Hazer", AF150, 0),
        ("LED Spray Fog", "<Type>Smoke", "<Type>Color Changer", SPRAY_FOG, 0),
        ("BEAM 230W 7R", '<Group Byte="0">Maintenance', '<Group Byte="0">Effect', BEAM, 15),
    ],
)
def test_a_pump_or_a_lamp_is_known_however_it_is_typed(model, old, new, fixture, channel, tmp_path):
    rig = RIG_ROOT / "QLC+ Fixtures"
    source, text = next(
        (path, text)
        for folder in (rig, SYSTEM_FIXTURES)
        for path in folder.glob("*.qxf")
        if f"<Model>{model}</Model>" in (text := path.read_text(encoding="utf-8"))
    )
    assert old in text
    (tmp_path / source.name).write_text(text.replace(old, new), encoding="utf-8")
    workspace = load("Vibra.qxw")
    level = level_fader(workspace)
    etree.SubElement(level, level[0].tag, Fixture=str(fixture)).text = str(channel)
    (offence,) = hazard_writes(workspace, FixtureLibrary.load([tmp_path, rig]))
    assert offence.endswith(f"channel {channel + 1}")
