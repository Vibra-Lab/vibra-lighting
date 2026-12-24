"""What in a line of text belongs in the owner's private notes, by kind."""

import re

_OCTETS = r"\.\d{1,3}\.\d{1,3}\b"
_KINDS = {
    "address": re.compile(
        r"(?<![\d.])(?:10\.\d{1,3}|192\.168|169\.254|172\.(?:1[6-9]|2\d|3[01])"
        rf"|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])){_OCTETS}"
        r"|\b(?:[0-9a-f]{2}:){5}[0-9a-f]{2}\b|\b(?:[0-9a-f]{2}-){5}[0-9a-f]{2}\b"
        # QLC+ 5 names itself after the machine's address, in hexadecimal.
        r"|QLC\+_[0-9a-f]{8}\b",
        re.I,
    ),
    # Not `settings.local.json` nor `threading.local()`.
    "host name": re.compile(r"\b[\w-]+\.(?:local|lan|internal|ts\.net)\b(?!\.\w|\()", re.I),
    "home folder": re.compile(
        r"/(?:Users|home)/(?!(?:Shared|runner|user)(?![\w.-]))[a-z][\w.-]*", re.I
    ),
    "e-mail address": re.compile(r"\b(?!git@)[\w.+-]+@[a-z\d-]+\.[a-z]{2,}", re.I),
    "secret": re.compile(
        r"\bgh[pousr]_\w{20}|\bgithub_pat_\w{20}|\bAKIA[0-9A-Z]{16}\b"
        r"|\bsk-[\w-]{20}|PRIVATE KEY[-]{5}"
    ),
    "session link": re.compile(r"claude\.ai/code/session_\w"),
    "order number": re.compile(r"\border\W+(?:number\W+)?\d{10,}", re.I),
}


def private_details(line: str) -> list[str]:
    """The kinds found, never the text itself: a failing test is public too."""
    return [kind for kind, pattern in _KINDS.items() if pattern.search(line)]
