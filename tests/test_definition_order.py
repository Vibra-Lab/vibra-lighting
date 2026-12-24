"""Each patched mode has its channels in the order the head really has them.

2026-12-24: the shows are pinned to their own bytes, so two swapped channels in
a definition only said "regenerate", and passed once that was done. On
2026-08-25 pan fine and tilt were the wrong way round and no wash swept.

The charts are typed from the manuals in Manual/. Three heads have none for the
mode they run in, so theirs hold what docs/rig.md records of the real head, and
the hand-built show, which lit the rig, vouches for the channels it writes.
A chart does not tell one ring or spot of a head from the next.
"""

import pytest
from channel_words import channel_names, channel_words
from qlctool.iter_local import iter_local
from qlctool.patched_fixtures import patched_fixtures
from qlctool.workspace import Workspace
from rig_root import RIG_ROOT

HEAD = "pan pan-fine tilt tilt-fine move-speed"
RGB, RGBW = "red green blue", "red green blue white"
BAR = ("CLB2.4 Compact LED PAR System", "14 Channel")


@pytest.mark.parametrize(
    "model, mode, chart",
    [
        # ProLights CromoWash 100, 3.12, 12 channels
        ("CromoWash100", "Advanced", f"{HEAD} {RGB} colour dimmer strobe reset"),
        # Chauvet MiN Wash (2008), "DMX Channel Summary 13 Channel Mode"
        ("MiN Wash", "13 Channel", f"{HEAD} level {RGB} colour speed effect unused"),
        # Mac Mah MAC WASH 1915Z, "2. 23 CHANNELS"
        (
            "MAC WASH 1915Z",
            "23 Channel",
            f"{HEAD} beam dimmer strobe {RGBW} {RGBW} {RGBW} effect speed reset",
        ),
        # SHEHDS 12x12W, "DMX Channel Summary-16 Channels Mode"
        (
            "Mini Led Moving Head",
            "16 Channels",
            f"pan tilt dimmer {RGBW} strobe move-speed colour speed effect speed"
            " pan-fine tilt-fine reset",
        ),
        # Audibax Geyser 2000 RGB, the DMX table: the same fogger under another name
        ("LED Spray Fog", "7 Channel", f"level dimmer {RGB} strobe effect"),
        # Stairville CLB2.4, 7.8
        (*BAR, f"dimmer {RGB} {RGB} {RGB} {RGB} strobe"),
        # docs/rig.md: tested on the hardware by the owner; the SC-295 chart agrees
        (
            "BEAM 230W 7R",
            "16 channel",
            "pan tilt pan-fine tilt-fine move-speed strobe dimmer colour colour gobo"
            " effect effect beam prism speed reset",
        ),
        # docs/rig.md: "dimmer, RGB, strobe, mode, 42 effects, speed", from the leaflet
        ("WX-60WPS-48PARTITION", "A MODE - DMX 8 CH", f"dimmer {RGB} strobe effect effect speed"),
        # docs/rig.md: "R, G, B, Dimmer, Strobe"
        ("PC-64 LED S", "Default", f"{RGB} dimmer strobe"),
    ],
)
def test_the_order_is_the_manuals(model, mode, chart):
    assert channel_words(model, mode) == chart.split()


def test_the_split_bar_adds_up_to_the_whole_one():
    parts = ("Master + PAR", "PAR", "PAR", "PAR + Strobe")
    split = [word for mode in parts for word in channel_words("CLB2.4 PAR head (split)", mode)]
    assert split == channel_words(*BAR)


# What the hand-built show sends to each model, by the scene that sends it.
COLOURS = {"Rojo": "red", "Verde": "green", "Azul": "blue"}
SCENES = {f"{name} {kind}": word for name, word in COLOURS.items() for kind in ("C", "LEDs")}
NO_WORDS = {"Generic Smoke", "LED Bar 240/8 RGB"}  # QLC+'s own definitions


def written(scene: str) -> dict[tuple[str, str], dict[int, int]]:
    """(model, mode) -> channel offset -> value."""
    root = Workspace.load(RIG_ROOT / "QLC+ Setups" / "DeluxeEventos2.qxw").root
    patched = {fixture.fixture_id: fixture for fixture in patched_fixtures(root)}
    (function,) = (f for f in iter_local(root, "Function") if f.get("Name") == scene)
    found = {}
    for value in iter_local(function, "FixtureVal"):
        fixture = patched[int(value.attrib["ID"])]
        numbers = [int(n) for n in (value.text or "").split(",") if n]
        if numbers and fixture.model not in NO_WORDS:
            found[fixture.model, fixture.mode] = dict(
                zip(numbers[::2], numbers[1::2], strict=True)
            )
    return found


@pytest.mark.parametrize("scene, colour", SCENES.items())
def test_the_hand_built_colours_are_those_colours(scene, colour):
    heads = written(scene)
    assert heads
    for head, values in heads.items():
        words = channel_words(*head)
        lit = {words[offset] for offset, value in values.items() if value}
        if head[0] == "BEAM 230W 7R":  # it has a wheel, and its half-colour twin
            assert [channel_names(*head)[offset] for offset in values] == ["Color Wheel"]
        else:
            assert lit == {colour}, head


def test_the_hand_built_light_opens_dimmers_and_nothing_strobes():
    heads = written("Luz ON Cabezas")
    assert {model for model, _ in heads} >= {"BEAM 230W 7R", "PC-64 LED S", "WX-60WPS-48PARTITION"}
    for (model, mode), values in heads.items():
        said = {channel_words(model, mode)[offset]: value for offset, value in values.items()}
        if model == "MiN Wash":  # one channel dims and strobes; 8 is its brightest
            assert said == {"level": 8}
        elif model == "BEAM 230W 7R":  # its shutter is open at the top
            assert said == {"strobe": 255, "dimmer": 255}
            assert list(values) == [5, 6]  # docs/rig.md: 6 is the shutter, 7 the dimmer
        else:
            assert said == {"dimmer": 255, "strobe": 0}, model


def test_the_hand_built_panel_effects_pick_auto_and_then_the_effect():
    ((model, mode), values), *others = written("Strobo LED - Effect 12").items()
    assert not others
    assert values == {5: 130, 6: 68}  # function, then which of its effects
    names = channel_names(model, mode)
    assert (names[5], names[6]) == ("Function", "Effect Modes (Auto Mode)")
