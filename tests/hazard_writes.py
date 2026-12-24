"""Where a workspace touches a lamp or reset channel, or gives a pump a fader."""

from lxml import etree
from qlctool.capabilities_of import capabilities_of
from qlctool.checks.build_show_graph import build_show_graph
from qlctool.checks.group_fixtures import group_fixtures
from qlctool.checks.lit import lit
from qlctool.checks.reach import reach
from qlctool.fixture_library import FixtureLibrary
from qlctool.fog_offsets import fog_offsets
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
        if capability.is_smoke:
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
    for slider in iter_local(root, "Slider"):
        for function_id in _played(slider):
            for fixture_id, written in reach(graph, groups, function_id).items():
                for channel, value in written.items():
                    if lit(value) and (fixture_id, channel) in pumps:
                        hazard = pumps[fixture_id, channel]
                        offences.append(f"fader {slider.get('Caption')} plays {hazard}")
    return offences


def _pairs(text: str | None) -> list[tuple[int, int]]:
    numbers = [int(n) for n in (text or "").split(",") if n.strip()]
    return list(zip(numbers[::2], numbers[1::2], strict=True))


def _played(slider: etree._Element) -> list[int]:
    """The function a Playback fader runs; every slider carries the tag, unset."""
    ids = [f.text for playback in iter_local(slider, "Playback") for f in playback if f.text]
    return [int(i) for i in ids if int(i) != 0xFFFFFFFF]
