"""Where a workspace touches a lamp or reset channel, or gives a pump a fader."""

from lxml import etree
from qlctool.capabilities_of import capabilities_of
from qlctool.checks.build_show_graph import build_show_graph
from qlctool.checks.group_fixtures import group_fixtures
from qlctool.checks.lit import lit
from qlctool.checks.reach import reach
from qlctool.fixture_library import FixtureLibrary
from qlctool.fog_offsets import fog_offsets
from qlctool.is_smoke_machine import is_smoke_machine
from qlctool.iter_local import iter_local
from qlctool.patched_fixtures import patched_fixtures
from qlctool.resolved_definition import resolved_definition
from qlctool.workspace import Workspace

Address = tuple[int, int]  # fixture id, channel offset

# A lamp or reset range makes its channel a maintenance one, whatever its group.
_PRESETS = ("Lamp", "Reset")


def hazard_writes(workspace: Workspace, library: FixtureLibrary) -> list[str]:
    """One line per offence, empty when the show is safe.

    A maintenance channel is known by the group or the presets its definition
    gives it, a pump by `fog_offsets`; neither by a name.
    """
    root = workspace.root
    for fixture in patched_fixtures(root):
        # `capabilities_of` leaves these out, and what is left out looks safe.
        assert resolved_definition(fixture, library), f"no definition for {fixture.name}"

    maintenance: dict[Address, str] = {}
    pumps: dict[Address, str] = {}
    capabilities = capabilities_of(root, library)
    for capability in capabilities:
        fixture = capability.fixture
        for offset, group in enumerate(capability.groups_by_offset):
            ranges = capability.capabilities_by_offset[offset]
            if group == "Maintenance" or any(r.preset.startswith(_PRESETS) for r in ranges):
                maintenance[fixture.fixture_id, offset] = f"{fixture.name} channel {offset + 1}"
        if is_smoke_machine(capability):
            for offset in fog_offsets(capability):
                pumps[fixture.fixture_id, offset] = f"{fixture.name} channel {offset + 1}"

    offences = []
    for function in iter_local(root, "Function"):
        if function.get("Type") == "Sequence":
            offences.append(f"{function.get('Name')} is a Sequence, whose steps are not read here")
        for written in iter_local(function, "FixtureVal"):
            for channel, value in _pairs(written.text):
                hazard = maintenance.get((int(written.attrib["ID"]), channel))
                if hazard and value:
                    offences.append(f"{function.attrib['Name']} writes {value} to {hazard}")

    # Everything a hand or the music can hold at a level: (who, fixture, channel).
    levels: list[tuple[str, int, int]] = []
    for slider in iter_local(root, "Slider"):
        who = f"fader {slider.get('Caption')}"
        for level in iter_local(slider, "Channel"):
            levels.append((who, int(level.attrib["Fixture"]), int(level.text or 0)))
    # A channel group has a fader of its own outside the console, and an input.
    for group in iter_local(root, "ChannelsGroup"):
        levels += [(f"channel group {group.get('Name')}", *pair) for pair in _pairs(group.text)]
    for bar in iter_local(root, "DMXChannels"):
        levels += [("audio bar", *pair) for pair in _pairs(bar.text)]
    for who, *address in levels:
        hazard = maintenance.get(tuple(address)) or pumps.get(tuple(address))
        if hazard:
            offences.append(f"{who} drives {hazard}")

    graph, groups = build_show_graph(root, capabilities), group_fixtures(root)
    for who, function_id in _players(root):
        for fixture_id, written in reach(graph, groups, function_id).items():
            for channel, value in written.items():
                if lit(value) and (fixture_id, channel) in pumps:
                    offences.append(f"{who} plays {pumps[fixture_id, channel]}")
    return offences


def _pairs(text: str | None) -> list[tuple[int, int]]:
    numbers = [int(n) for n in (text or "").split(",") if n.strip()]
    return list(zip(numbers[::2], numbers[1::2], strict=True))


def _players(root: etree._Element) -> list[tuple[str, int]]:
    """Every function a fader or the music runs: (who, function id)."""
    pressed: dict[str | None, list[str | None]] = {}
    for button in iter_local(root, "Button"):
        pressed[button.get("ID")] = [f.get("ID") for f in iter_local(button, "Function")]
    for cues in iter_local(root, "CueList"):
        pressed[cues.get("ID")] = [chaser.text for chaser in iter_local(cues, "Chaser")]

    players: list[tuple[str, str | None]] = []
    for slider in iter_local(root, "Slider"):
        who = f"fader {slider.get('Caption')}"
        # QLC+ 4 writes Playback; QLC+ 5 reads it and saves Adjust.
        players += [(who, f.text) for play in iter_local(slider, "Playback") for f in play]
        players += [(who, adjust.get("Function")) for adjust in iter_local(slider, "Adjust")]
    for tag in ("VolumeBar", "SpectrumBar"):
        for bar in iter_local(root, tag):
            runs = [bar.get("FunctionID"), *pressed.get(bar.get("WidgetID"), [])]
            players += [("audio bar", function_id) for function_id in runs]
    # An unset function is saved as the largest id, which reaches nothing.
    return [(who, int(function_id)) for who, function_id in players if function_id]
