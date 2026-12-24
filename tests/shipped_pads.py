"""What each pad fires on the shipped console, in the console's own words."""

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from qlctool.leading_glyph import leading_glyph


def shipped_pads(palette: Path) -> dict[tuple[int, int], str]:
    """(bank, pad) -> the caption of its button, without glyph, sentence or key."""
    shipped = json.loads(palette.read_text(encoding="utf-8"))
    workspace = ET.parse(palette.with_name(shipped["show"]["workspace"])).getroot()
    captions = {w.get("ID"): w.get("Caption") for w in workspace.iter() if w.get("Caption")}
    return {
        (entry["bank"], entry["pad"]): " / ".join(
            re.split(" — | · ", leading_glyph(captions[str(widget)])[1])[0]
            for widget in entry["widgets"]
        )
        for entry in shipped["pads"]
    }
