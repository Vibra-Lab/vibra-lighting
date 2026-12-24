"""The ranges that keep a head lit, moving or alive say what the head does.

2026-12-24: a definition that labelled them wrong passed every test once the
shows were regenerated. Each row is a boundary that has cost something: the
MiN Wash's closed band and the wide end of the MAC WASH's zoom were both
backwards or missing until September 2026, and 100-105 puts out a 7R's lamp.
"""

import pytest
from channel_words import NS, definition


@pytest.mark.parametrize(
    "model, channel, value, meaning",
    [
        # Measured by the owner; the SC-295 chart agrees (docs/rig.md, the 7R's row)
        ("BEAM 230W 7R", "Strobe", 2, "ShutterClose"),
        ("BEAM 230W 7R", "Strobe", 3, "ShutterOpen"),
        ("BEAM 230W 7R", "Strobe", 241, "ShutterOpen"),
        ("BEAM 230W 7R", "Prism", 127, "PrismEffectOff"),
        ("BEAM 230W 7R", "Prism", 128, "PrismEffectOn"),
        ("BEAM 230W 7R", "Reset", 100, "LampOff"),
        ("BEAM 230W 7R", "Reset", 105, "LampOff"),
        ("BEAM 230W 7R", "Reset", 200, "LampOn"),
        ("BEAM 230W 7R", "Reset", 206, "ResetAll"),
        # Algam MW19x15Z, the same head, manualslib 3158887 p. 16-17. Not the
        # MW19x15ZX in Manual/, whose ranges are another firmware's.
        ("MAC WASH 1915Z", "Zoom", 0, "BigToSmall"),
        ("MAC WASH 1915Z", "Zoom", 255, "BigToSmall"),
        # Mac Mah MAC WASH 1915Z, "2. 23 CHANNELS": Reset (255)
        ("MAC WASH 1915Z", "Reset", 255, "ResetAll"),
        # ProLights CromoWash 100, 3.12
        ("CromoWash100", "Strobe", 9, "ShutterOpen"),
        ("CromoWash100", "Control", 200, "ResetAll"),
        ("CromoWash100", "Control", 219, "ResetAll"),
        # Chauvet MiN Wash (2008), "DMX Channel Values (13 Channel)"
        ("MiN Wash", "Dimmer/Strobe", 7, "Closed"),
        ("MiN Wash", "Dimmer/Strobe", 8, "100-0%"),
        ("MiN Wash", "Dimmer/Strobe", 134, "100-0%"),
        ("MiN Wash", "Dimmer/Strobe", 135, "Strobe"),
        ("MiN Wash", "Dimmer/Strobe", 240, "Open"),
        # SHEHDS 12x12W, "DMX Channel Summary-16 Channels Mode"
        ("Mini Led Moving Head", "Reset", 150, "ResetAll"),
        ("Mini Led Moving Head", "Reset", 200, "ResetAll"),
    ],
)
def test_the_value_means_what_the_head_does(model, channel, value, meaning):
    (found,) = (c for c in definition(model).iterfind(f"{NS}Channel") if c.get("Name") == channel)
    (said,) = (
        band
        for band in found.iterfind(f"{NS}Capability")
        if int(band.get("Min", "")) <= value <= int(band.get("Max", ""))
    )
    assert meaning == said.get("Preset") or (said.text or "").startswith(meaning), said.text
