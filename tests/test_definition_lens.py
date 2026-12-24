"""A definition that states a beam angle states both ends of it.

2026-12-24: the 7R and the Mini gave a widest angle (3.8 and 8 degrees) and a
narrowest of 0. QLC+'s 3D view reads 0 as "not stated" and uses 10
(`MainView3D::initializeFixture`), and a head with no zoom channel is drawn at
the narrowest end, so the rig's needles came out nearly three times too wide.
Both at 0 is honest: nobody knows the angle.
"""

import pytest
from qlctool.load_definition import load_definition
from rig_root import RIG_ROOT

DEFINITIONS = sorted((RIG_ROOT / "QLC+ Fixtures").glob("*.qxf"))


def test_there_are_definitions_to_check():
    assert DEFINITIONS


@pytest.mark.parametrize("path", DEFINITIONS, ids=lambda p: p.stem)
def test_the_lens_states_both_ends_or_neither(path):
    optics = load_definition(path).optics
    assert optics is not None, "no <Physical> block"
    narrowest, widest = optics.degrees_min, optics.degrees_max
    assert (narrowest == 0) == (widest == 0), f"{narrowest}-{widest} degrees: 0 is drawn as 10"
    assert narrowest <= widest
