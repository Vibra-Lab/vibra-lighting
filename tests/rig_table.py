"""The rows of one table on the rig page."""

import re


def rig_table(page: str, header: str) -> list[list[str]]:
    """The cells of every row under the table header that starts with `header`."""
    lines = page.splitlines()
    first = next(i for i, line in enumerate(lines) if line.startswith(header)) + 2
    rows = []
    for line in lines[first:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]])
    return rows
