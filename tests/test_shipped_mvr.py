"""The MVR that ships next to a show is the export of that show (2026-12-24).

The 3D viewer reads `Vibra-split.mvr`, not the workspace. The tablet's map and
the pad's palette are pinned to theirs; this one was not, so a fixture moved or
redefined would have left the viewer on the old rig with nothing to notice.
"""

import pytest
from mvr_contents import mvr_contents
from qlctool.cli import main
from rig_root import RIG_ROOT

SETUPS = RIG_ROOT / "QLC+ Setups"
SHIPPED = sorted(SETUPS.glob("*.mvr"))


def test_at_least_one_package_ships():
    assert SHIPPED


@pytest.mark.parametrize("path", SHIPPED, ids=lambda p: p.name)
def test_the_shipped_package_is_the_export_of_its_workspace(path, tmp_path):
    workspace = path.with_suffix(".qxw")
    exported = tmp_path / path.name
    assert main(["mvr", str(workspace), "--out", str(exported)]) == 0
    shipped, fresh = mvr_contents(path.read_bytes()), mvr_contents(exported.read_bytes())
    stale = sorted(
        name for name in shipped.keys() | fresh.keys() if shipped.get(name) != fresh.get(name)
    )
    assert not stale, (
        f"{path.name} is not the export of {workspace.name} (differs in {', '.join(stale)}); "
        f"run `qlctool mvr '{workspace}'`"
    )
