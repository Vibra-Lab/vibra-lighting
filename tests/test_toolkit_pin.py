"""The suite runs against the pinned toolkit, and says so when it does not.

2026-12-24: a checkout whose .venv kept v0.2.0 under a v0.2.7 pin failed three
tests with errors about bursts and hashes, none of which named the cause, and
`newshow` run from it would have written an old show without a word.
"""

import json
from types import SimpleNamespace

import pytest
import toolkit_drift as module
from pinned_toolkit import pinned_toolkit
from toolkit_drift import toolkit_drift


def _install(monkeypatch, direct_url: dict | None) -> None:
    text = None if direct_url is None else json.dumps(direct_url)
    monkeypatch.setattr(
        module, "distribution", lambda name: SimpleNamespace(read_text=lambda file: text)
    )


def test_the_installed_toolkit_is_the_pinned_release():
    drift = toolkit_drift()
    assert drift is None, drift


def test_2026_12_24_an_older_release_is_named_with_the_pin(monkeypatch):
    _install(monkeypatch, {"vcs_info": {"requested_revision": "v0.0.1"}})
    drift = toolkit_drift()
    assert "v0.0.1" in drift
    assert pinned_toolkit()[1] in drift


def test_the_same_tag_of_a_fork_is_drift(monkeypatch):
    origin = {"requested_revision": pinned_toolkit()[1]}
    _install(monkeypatch, {"url": "https://example.com/fork/qlctool.git", "vcs_info": origin})
    assert "from another repository" in toolkit_drift()


@pytest.mark.parametrize("direct_url", [None, {"dir_info": {"editable": True}}])
def test_an_install_without_a_tag_is_drift(monkeypatch, direct_url):
    _install(monkeypatch, direct_url)
    assert "from no tag" in toolkit_drift()
