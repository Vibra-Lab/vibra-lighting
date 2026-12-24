"""Fixture ids as the rig page writes them: `6-12, 29-36`."""


def fixture_id_list(text: str) -> set[int]:
    ids: set[int] = set()
    for part in text.split(","):
        first, _, last = part.strip().partition("-")
        ids.update(range(int(first), int(last or first) + 1))
    return ids
