"""What each channel of a mode does, in the words the manuals' charts use."""

import xml.etree.ElementTree as ET

from rig_root import RIG_ROOT

NS = "{http://www.qlcplus.org/FixtureDefinition}"
_PRESETS = {
    "PositionPan": "pan",
    "PositionPanFine": "pan-fine",
    "PositionTilt": "tilt",
    "PositionTiltFine": "tilt-fine",
    "SpeedPanTiltFastSlow": "move-speed",
    "IntensityRed": "red",
    "IntensityGreen": "green",
    "IntensityBlue": "blue",
    "IntensityWhite": "white",
    "IntensityDimmer": "dimmer",
    "IntensityMasterDimmer": "dimmer",
    "ShutterStrobeSlowFast": "strobe",
    "BeamFocusFarNear": "beam",
}
_GROUPS = {"Intensity": "level", "Shutter": "strobe", "Maintenance": "reset", "Nothing": "unused"}


def definition(model: str) -> ET.Element:
    roots = (ET.parse(path).getroot() for path in (RIG_ROOT / "QLC+ Fixtures").glob("*.qxf"))
    (found,) = (root for root in roots if root.findtext(f"{NS}Model") == model)
    return found


def channel_words(model: str, mode: str) -> list[str]:
    """One word a channel, from its preset or else its group, never its name."""
    root = definition(model)
    words = {}
    for channel in root.iterfind(f"{NS}Channel"):
        group = channel.findtext(f"{NS}Group") or "none"
        words[channel.get("Name")] = _PRESETS.get(
            channel.get("Preset", ""), _GROUPS.get(group, group.lower())
        )
    return [words[name] for name in channel_names(model, mode)]


def channel_names(model: str, mode: str) -> list[str]:
    root = definition(model)
    (found,) = (m for m in root.iterfind(f"{NS}Mode") if m.get("Name") == mode)
    ordered = sorted(found.iterfind(f"{NS}Channel"), key=lambda c: int(c.get("Number", "")))
    return [channel.text or "" for channel in ordered]
