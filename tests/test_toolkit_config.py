"""qlctool.toml leads `qlctool install` to every file the show Mac needs.

2026-12-24: the suite names the fixture folder itself, so nothing read this
file. With a wrong folder in it, `install` copies less and says nothing, and
its --check, which follows the same plan, calls the Mac up to date.
"""

from pathlib import Path

from qlctool.install_plan import install_plan
from qlctool.read_toolkit_config import read_toolkit_config
from rig_root import RIG_ROOT


def test_the_install_plan_carries_every_shipped_file():
    plan = install_plan(read_toolkit_config(RIG_ROOT / "qlctool.toml"), Path("user"), Path("app"))
    shipped = {
        *(RIG_ROOT / "QLC+ Fixtures").glob("*.qxf"),
        *(RIG_ROOT / "QLC+ InputProfiles").glob("*.qxi"),
        *(RIG_ROOT / "QLC+ Setups" / "Gobos").glob("*/*.png"),
    }
    assert {step.source for step in plan} == shipped
