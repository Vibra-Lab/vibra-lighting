"""What the operator's manual says each pad does, bank by bank."""

import re

CELL = re.compile(r"\*\*(\d+)\*\* ([^|]+?) \|")


def manual_pads(manual: str) -> dict[tuple[int, int], str]:
    """(bank, pad) -> the name in its cell. The first grid is bank 1, the second bank 2."""
    section = manual.split("\n## The SMC-PAD\n")[1].split("\n## ")[0]
    pads: dict[tuple[int, int], str] = {}
    for number, name in CELL.findall(section):
        pad = int(number)
        pads[(2 if (1, pad) in pads else 1, pad)] = name
    return pads
