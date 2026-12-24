"""A QLC+ that cannot run is a failure the report names, not a traceback.

2026-12-24: on a machine without QLC+, `vibra_compare.py --validate` died on the
first workspace and never printed the hashes and findings it had worked out.
"""

from pathlib import Path
from types import SimpleNamespace

import load_verdict as module
import pytest
import vibra_compare
from load_verdict import load_verdict


@pytest.mark.parametrize("error", [FileNotFoundError("no QLC+"), RuntimeError("saved patches")])
def test_a_validator_that_cannot_run_is_not_a_pass(monkeypatch, error):
    def refuse(path):
        raise error

    monkeypatch.setattr(module, "validate_workspace", refuse)
    assert load_verdict(Path("Vibra.qxw")) == (False, f"NOT validated: {error}")


@pytest.mark.parametrize(
    "errors, expected",
    [([], (True, "QLC+ loaded it")), (["a", "b"], (False, "QLC+ reported 2 problem(s)"))],
)
def test_the_verdict_is_the_result(monkeypatch, errors, expected):
    result = SimpleNamespace(ok=not errors, errors=errors)
    monkeypatch.setattr(module, "validate_workspace", lambda path: result)
    assert load_verdict(Path("Vibra.qxw")) == expected


def test_the_three_lines_are_printed_and_the_run_fails(monkeypatch, capsys):
    monkeypatch.setattr(vibra_compare, "load_verdict", lambda path: (False, "NOT validated: x"))
    assert vibra_compare.main(["--validate"]) == 1
    lines = [line for line in capsys.readouterr().out.splitlines() if "finding(s)" in line]
    assert len(lines) == 3
    assert all(line.endswith("identical, 0 finding(s), NOT validated: x") for line in lines)
