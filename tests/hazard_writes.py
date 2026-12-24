"""Where a workspace touches a lamp or reset channel, or gives a pump a fader."""

from qlctool.capabilities_of import capabilities_of
from qlctool.fixture_library import FixtureLibrary
from qlctool.fog_offsets import fog_offsets
from qlctool.iter_local import iter_local
from qlctool.workspace import Workspace

Address = tuple[int, int]  # fixture id, channel offset


def hazard_writes(workspace: Workspace, library: FixtureLibrary) -> list[str]:
    """One line per offence, empty when the show is safe.

    A maintenance channel is known by the group its definition gives it, a pump
    by `fog_offsets`; neither by a name.
    """
    maintenance: dict[Address, str] = {}
    pumps: dict[Address, str] = {}
    for capability in capabilities_of(workspace.root, library):
        fixture = capability.fixture
        definition = library.get(fixture.manufacturer, fixture.model)
        assert definition is not None, f"no definition for {fixture.name}"
        for offset, group in enumerate(definition.mode_groups(fixture.mode)):
            if group == "Maintenance":
                maintenance[fixture.fixture_id, offset] = f"{fixture.name} channel {offset + 1}"
        if definition.fixture_type == "Smoke":
            for offset in fog_offsets(capability):
                pumps[fixture.fixture_id, offset] = f"{fixture.name} channel {offset + 1}"

    offences = []
    for function in iter_local(workspace.root, "Function"):
        for written in iter_local(function, "FixtureVal"):
            numbers = [int(n) for n in (written.text or "").split(",") if n.strip()]
            for channel, value in zip(numbers[::2], numbers[1::2], strict=True):
                hazard = maintenance.get((int(written.attrib["ID"]), channel))
                if hazard and value:
                    offences.append(f"{function.attrib['Name']} writes {value} to {hazard}")
    for slider in iter_local(workspace.root, "Slider"):
        for level in iter_local(slider, "Channel"):
            address = (int(level.attrib["Fixture"]), int(level.text or 0))
            hazard = maintenance.get(address) or pumps.get(address)
            if hazard:
                offences.append(f"fader {slider.attrib['Caption']} drives {hazard}")
    return offences
