"""What the operator's manual says each key fires and where."""

import re

ROW = re.compile(r"^\| `([^`\s]+)` \| ([^|(]+?)(?: \([^|]*)? \| ([^|]+?) \|$", re.MULTILINE)


def manual_keys(manual: str) -> dict[str, tuple[set[str], set[str]]]:
    """key -> (names, places), one row per key and function.

    The name is the function's own; what a row says in parentheses is for the
    reader.
    """
    section = manual.split("\n## Keyboard\n")[1].split("\n## ")[0]
    keys: dict[str, tuple[set[str], set[str]]] = {}
    for key, name, place in ROW.findall(section):
        names, places = keys.setdefault(key, (set(), set()))
        names.add(name)
        places.add(place)
    return keys
