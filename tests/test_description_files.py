"""Each description reads and writes the files of its own show.

2026-12-24: the suite always names the output itself, so nothing read the line
the command in AGENTS.md obeys. `output = "Vibra.qxw"` in vibra-beats.toml
would have written the beats show over the main one.
"""

import json
import tomllib

import pytest
from rig_root import RIG_ROOT

BASELINE = json.loads((RIG_ROOT / "tests" / "vibra_baseline.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("show", BASELINE)
def test_the_files_are_the_shows_own(show):
    entry = BASELINE[show]
    description = RIG_ROOT / "QLC+ Setups" / entry["description"]
    rig = tomllib.loads(description.read_text(encoding="utf-8"))["rig"]
    assert rig["output"] == show
    assert (rig["workspace"], rig["stage_plot"]) == (entry["source"], entry["plot"])
