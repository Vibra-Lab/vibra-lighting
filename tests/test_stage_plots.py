"""Both stage plots hang the rig the way docs/rig.md says the owner builds it.

2026-12-24: the plots are pinned to the shows made from them, so a head moved
or turned over in one passed once the shows were regenerated. On 2026-08-25
the six truss PARs were tilted the wrong way and lit the wall behind the stage.
"""

import json
from itertools import groupby

import pytest
from rig_root import RIG_ROOT
from rig_table import rig_table

PAGE = (RIG_ROOT / "docs" / "rig.md").read_text(encoding="utf-8")
PLOTS = ["vibra-stage-plot.json", "vibra-stage-plot-split.json"]
MOVERS = {"BEAM 230W 7R": "7R", "MAC WASH 1915Z": "wash"}
AIMED = {
    "PC-64 LED S": ("PAR", "Six truss PARs"),
    "WX-60WPS-48PARTITION": ("pixel", "Four pixel panels, both LED bars"),
    "LED Bar 240/8 RGB": ("bar", "Four pixel panels, both LED bars"),
    "CLB2.4 Compact LED PAR System": ("grid", "Two downstage grids"),
    "CLB2.4 PAR head (split)": ("grid", "Two downstage grids"),
}


def standing(plot: str) -> list[dict]:
    """What is on stage; the spares are in the patch and hidden."""
    text = (RIG_ROOT / "QLC+ Setups" / plot).read_text(encoding="utf-8")
    return [fixture for fixture in json.loads(text)["fixtures"] if not fixture.get("hidden")]


@pytest.mark.parametrize("plot", PLOTS)
@pytest.mark.parametrize("truss, downstage", [("**Back truss", False), ("**Front truss", True)])
def test_the_trusses_hang_in_the_owners_order(plot, truss, downstage):
    (row,) = rig_table(PAGE[PAGE.index(truss) :], "| 1 | 2 |")
    names = MOVERS | {model: name for model, (name, _) in AIMED.items()}
    hung = sorted(
        (f["x"], names[f["model"]])
        for f in standing(plot)
        if f["y"] >= 3000 and (f["z"] > 5000) == downstage
    )
    # A grid is one fixture in one plot and four heads in a row in the other.
    order = [
        name for name, run in groupby(n for _, n in hung) for _ in ([1] if name == "grid" else run)
    ]
    assert order == [cell.strip("*") for cell in row]


@pytest.mark.parametrize("plot", PLOTS)
def test_everything_is_turned_as_the_page_says(plot):
    angles = {row[0]: int(row[1].strip("`")) for row in rig_table(PAGE, "| Fixture | `x_rot` |")}
    for fixture in standing(plot):
        model, turned = fixture["model"], fixture.get("x_rot", 0)
        if model in MOVERS:
            hanging = "Four truss movers" if fixture["y"] >= 3000 else "Two beams on flightcases"
            assert turned == angles[hanging], fixture
        elif model in AIMED:
            assert turned == angles[AIMED[model][1]], fixture


def test_the_two_plots_differ_only_in_the_split_grids():
    whole, split = (
        sorted(
            (f["model"], f["x"], f["y"], f["z"], f.get("x_rot", 0))
            for f in standing(plot)
            if not f["model"].startswith("CLB2.4")
        )
        for plot in PLOTS
    )
    assert whole == split
