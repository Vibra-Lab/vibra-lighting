"""A QLC+ that cannot run is a failure the report names, not a traceback or a pass.

2026-12-24: on a machine without QLC+, `vibra_compare.py --validate` died on the
first workspace and never printed the hashes and findings it had worked out.
The same day's review ran it with a QLC+ that lacked a library: it said so,
exited 127, and all three shows were reported as loaded.
"""

import json
from pathlib import Path

import load_verdict as module
import pytest
import vibra_compare
from load_verdict import load_verdict
from qlctool.qml_loaded_markers import QML_LOADED_MARKERS
from rig_root import RIG_ROOT

SHOW = RIG_ROOT / "QLC+ Setups" / "Vibra.qxw"
BANNER = "echo 'Q Light Controller Plus version 4.14.3'"


@pytest.fixture
def qlcplus(tmp_path, monkeypatch):
    """Install a stand-in program as the QLC+ to run; `exec` so none outlives its test."""

    def install(script: str, name: str = "qlcplus", mode: int = 0o755) -> Path:
        program = tmp_path / name
        program.write_text(script, encoding="utf-8")
        program.chmod(mode)
        monkeypatch.setenv("QLCTOOL_QLCPLUS", str(program))
        monkeypatch.setenv("QLCTOOL_ALLOW_SAVED_IO", "1")
        return program

    return install


def test_a_widgets_build_that_starts_and_stays_up_has_loaded_it(qlcplus, monkeypatch):
    monkeypatch.setattr(module, "WIDGETS_QUIET_SECONDS", 0.5)
    qlcplus(f"#!/bin/sh\n{BANNER}\nexec sleep 20\n")
    assert load_verdict(SHOW) == (True, "QLC+ loaded it")


def test_one_that_is_slow_to_reach_the_workspace_is_still_heard(qlcplus):
    complaint = 'No fixture definition found for "X" "Y"'
    qlcplus(f"#!/bin/sh\n{BANNER}\nsleep 2\necho '{complaint}'\nexec sleep 20\n")
    loaded, words = load_verdict(SHOW)
    assert not loaded and words.startswith("QLC+ reported 1 problem(s): ") and complaint in words


def test_a_qml_build_that_reaches_its_marker_has_loaded_it(qlcplus):
    qlcplus(f"#!/bin/sh\necho '{QML_LOADED_MARKERS[0]}'\nexec sleep 20\n", name="qlcplus-qml")
    assert load_verdict(SHOW) == (True, "QLC+ loaded it")


def test_the_new_name_of_the_qml_build_is_not_a_pass(qlcplus):
    qlcplus(f"#!/bin/sh\n{BANNER}\necho 'Unknown option'\nexit 1\n", name="qlcplus5")
    assert load_verdict(SHOW) == (
        False,
        "NOT validated: the pinned qlctool cannot drive qlcplus5",
    )


@pytest.mark.parametrize("error", [RuntimeError("saved patches"), ValueError("bad settings")])
def test_a_refusal_to_start_is_named(qlcplus, monkeypatch, error):
    def refuse(*args, **options):
        raise error

    qlcplus("#!/bin/sh\n")
    monkeypatch.setattr(module, "validate_workspace", refuse)
    assert load_verdict(SHOW) == (False, f"NOT validated: {error}")


@pytest.mark.parametrize(
    "said, code",
    [("error while loading shared libraries: libqlcplusengine.so.1", 127), ("some program version 1", 1)],
)
def test_one_that_dies_at_once_has_not(qlcplus, said, code):
    qlcplus(f"#!/bin/sh\necho '{said}'\nexit {code}\n")
    assert load_verdict(SHOW) == (False, f"NOT validated: QLC+ did not start, it said: {said}")


def test_a_qml_build_that_dies_says_how(qlcplus):
    qlcplus(f"#!/bin/sh\n{BANNER}\nexit 3\n", name="qlcplus-qml")
    loaded, words = load_verdict(SHOW)
    assert not loaded and "exit code 3" in words


@pytest.mark.parametrize("script, mode", [("#!/bin/sh\n", 0o644), ("not a program", 0o755)])
def test_a_file_that_cannot_be_run_is_named(qlcplus, script, mode):
    qlcplus(script, mode=mode)
    loaded, words = load_verdict(SHOW)
    assert not loaded and words.startswith("NOT validated: [Errno ")


def test_no_qlcplus_at_all_is_named(tmp_path, monkeypatch):
    monkeypatch.setenv("QLCTOOL_QLCPLUS", str(tmp_path / "gone"))
    loaded, words = load_verdict(SHOW)
    assert not loaded and words.startswith("NOT validated: ")


@pytest.fixture
def shipped_as_regenerated(monkeypatch):
    """The shipped files stand in for a regeneration, which has its own test."""
    baseline = json.loads(
        Path(vibra_compare.__file__).with_name("vibra_baseline.json").read_text(encoding="utf-8")
    )

    def regenerate(folder, use_descriptions):
        for name in baseline:
            (folder / name).write_bytes((RIG_ROOT / "QLC+ Setups" / name).read_bytes())
        return {name: entry["sha256"] for name, entry in baseline.items()}

    monkeypatch.setattr(vibra_compare, "regenerate_vibra", regenerate)
    monkeypatch.setattr(vibra_compare, "check_workspace", lambda *_: [])
    monkeypatch.setattr(vibra_compare, "toolkit_drift", lambda: None)
    return regenerate


@pytest.mark.parametrize("verdicts, code", [("+++", 0), ("---", 1), ("-++", 1), ("++-", 1)])
def test_one_show_that_does_not_load_fails_the_run(
    shipped_as_regenerated, monkeypatch, capsys, verdicts, code
):
    said = iter(verdicts)
    monkeypatch.setattr(vibra_compare, "load_verdict", lambda path: (next(said) == "+", "words"))
    assert vibra_compare.main(["--validate"]) == code
    lines = [line for line in capsys.readouterr().out.splitlines() if "finding(s)" in line]
    assert len(lines) == 3
    assert all(line.endswith("identical, 0 finding(s), words") for line in lines)


def test_without_validate_nothing_is_loaded(shipped_as_regenerated, monkeypatch):
    monkeypatch.setattr(vibra_compare, "load_verdict", lambda path: pytest.fail("ran QLC+"))
    assert vibra_compare.main([]) == 0


@pytest.mark.parametrize("wrong", ["hash", "finding", "drift"])
def test_each_other_failure_fails_the_run(shipped_as_regenerated, monkeypatch, wrong):
    if wrong == "hash":
        monkeypatch.setattr(
            vibra_compare,
            "regenerate_vibra",
            lambda *a, **k: shipped_as_regenerated(*a, **k) | {"Vibra.qxw": "0" * 64},
        )
    elif wrong == "finding":
        monkeypatch.setattr(vibra_compare, "check_workspace", lambda *_: ["a finding"])
    else:
        monkeypatch.setattr(vibra_compare, "toolkit_drift", lambda: "another release")
    assert vibra_compare.main([]) == 1
