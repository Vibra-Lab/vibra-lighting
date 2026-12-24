"""The rig page describes the patch that ships.

2026-12-24: it still said 29 fixtures and two pixel panels, months after the
other two panels, the vertical smoke and the MAC WASH were patched, and no page
gave the DMX start addresses. Somebody sets the addresses on the machines from
these tables, so they are compared with the shipped workspaces.
"""

import re

import pytest
from fixture_id_list import fixture_id_list
from qlctool.fixture_groups import fixture_groups
from qlctool.patched_fixtures import patched_fixtures
from qlctool.workspace import Workspace
from rig_root import RIG_ROOT
from rig_table import rig_table

SETUPS = RIG_ROOT / "QLC+ Setups"
PAGE = (RIG_ROOT / "docs" / "rig.md").read_text(encoding="utf-8")
WORKSPACES = ["Vibra.qxw", "Vibra-beats.qxw", "Vibra-split.qxw"]
SPLIT_MODEL = "CLB2.4 PAR head (split)"


def shipped_root(workspace):
    return Workspace.load(SETUPS / workspace).root


@pytest.mark.parametrize("workspace", WORKSPACES)
def test_the_fixture_table_is_the_patch(workspace):
    documented = {
        (re.sub(r" \(.*\)$", "", name), mode, int(channels), int(start))
        for _, name, mode, channels, starts, _ in rig_table(PAGE, "| Qty |")
        for start in starts.split(",")
    }
    shipped = {
        (f"{f.manufacturer} {f.model}", f.mode, f.channels, f.address + 1)
        for f in patched_fixtures(shipped_root(workspace))
        if f.model != SPLIT_MODEL
    }
    if workspace == "Vibra-split.qxw":  # its CLB2.4 are the split table's
        documented = {row for row in documented if "CLB2.4" not in row[0]}
    assert documented == shipped


def test_the_quantities_are_the_number_of_addresses():
    for quantity, name, _, _, starts, _ in rig_table(PAGE, "| Qty |"):
        assert int(quantity) == len(starts.split(",")), name


def test_the_split_table_is_the_split_patch():
    documented = [
        (name, re.match(r"`([^`]+)`", mode)[1], addresses)
        for addresses, name, mode in rig_table(PAGE, "| DMX (bar 1) |")
    ]
    heads = [
        f for f in patched_fixtures(shipped_root("Vibra-split.qxw")) if f.model == SPLIT_MODEL
    ]
    shipped = [(f.name, f.mode, f"{f.address + 1}-{f.address + f.channels}") for f in heads]
    assert documented == shipped[:4]
    assert [(f.mode, f.address - 14) for f in heads[4:]] == [(f.mode, f.address) for f in heads[:4]]


@pytest.mark.parametrize("workspace", WORKSPACES)
def test_the_group_table_is_the_shipped_groups(workspace):
    """Where the split patch differs, the table gives the other two in parentheses."""
    documented = {}
    for group_id, name, grid, fixtures in rig_table(PAGE, "| ID | Name |"):
        other_grid = re.search(r"\((\d+x\d+) on the pre-split patch\)", grid)
        other_ids = re.search(r"\(([\d, -]+) on the pre-split patch\)", fixtures)
        ids = fixture_id_list(re.match(r"[\d, -]*\d", fixtures)[0])
        grid = re.match(r"\d+x\d+", grid)[0]
        if workspace != "Vibra-split.qxw":
            grid = other_grid[1] if other_grid else grid
            ids = fixture_id_list(other_ids[1]) if other_ids else ids
        documented[int(group_id)] = (name, grid, ids)
    shipped = {
        g.group_id: (g.name, f"{g.width}x{g.height}", set(g.fixture_ids))
        for g in fixture_groups(shipped_root(workspace))
    }
    assert documented == shipped


@pytest.mark.parametrize("workspace", WORKSPACES)
def test_the_opening_lines_count_the_patch(workspace):
    """34 fixtures (40 split), 1-390 with 299 and 300 free, and no address used twice."""
    patched = patched_fixtures(shipped_root(workspace))
    used = sorted(a + 1 for f in patched for a in range(f.address, f.address + f.channels))
    assert used == [a for a in range(1, 391) if a not in (299, 300)]
    assert {f.universe for f in patched} == {0}
    count = f"as {len(patched)}," if workspace == "Vibra-split.qxw" else f"\n{len(patched)} patched"
    assert count in PAGE
    assert "DMX addresses 1-390 with 299 and 300\nfree" in PAGE
