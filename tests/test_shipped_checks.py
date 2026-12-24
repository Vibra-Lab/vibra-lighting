"""The shipped shows pass every rule `qlctool check` has.

2026-12-24: only `vibra_compare.py`, run by hand, asked. With the spray fogger's
pump marked as an effect, the 2026-08-29 bug of smoke that keeps coming after
the button is let go, the suite stayed green while the checker had 8 findings.
"""

import pytest
from qlctool.checks.check_workspace import check_workspace
from qlctool.fixture_library import FixtureLibrary
from qlctool.workspace import Workspace
from rig_root import RIG_ROOT


@pytest.mark.parametrize("name", ["Vibra.qxw", "Vibra-beats.qxw", "Vibra-split.qxw"])
def test_the_checker_finds_nothing(name):
    workspace = Workspace.load(RIG_ROOT / "QLC+ Setups" / name)
    assert check_workspace(workspace, FixtureLibrary.load()) == []
