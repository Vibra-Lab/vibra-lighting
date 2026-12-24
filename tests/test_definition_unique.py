"""One definition for each model.

2026-12-24: QLC+ keeps the first definition it reads of a model and drops the
next (`QLCFixtureDefCache::addFixtureDef`), and the toolkit keeps the last, so
with a forgotten copy the show is built for one head and played on another.
"""

from collections import Counter

from qlctool.load_definition import load_definition
from rig_root import RIG_ROOT


def test_no_model_is_defined_twice():
    definitions = map(load_definition, (RIG_ROOT / "QLC+ Fixtures").glob("*.qxf"))
    models = Counter((d.manufacturer, d.model) for d in definitions)
    assert models and max(models.values()) == 1, models.most_common(1)
