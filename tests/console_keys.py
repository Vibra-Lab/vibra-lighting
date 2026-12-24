"""Every key a workspace's console answers to: what it fires and where."""

import xml.etree.ElementTree as ET
from pathlib import Path

NS = "{http://www.qlcplus.org/Workspace}"


def console_keys(path: Path) -> dict[str, tuple[set[str], set[str]]]:
    """key -> (names of what it fires, pages it is on, counted from 1).

    A button is named by its function, or by its action when it drives none; a
    speed dial by its caption. The two keys that turn the page have no page.
    """
    root = ET.parse(path).getroot()
    functions = {
        f.get("ID"): f.get("Name") for f in root.iterfind(f"{NS}Engine/{NS}Function")
    }
    keys: dict[str, tuple[set[str], set[str]]] = {}

    def add(key: str | None, name: str, page: str) -> None:
        if not key:  # a flash button without a key still writes an empty <Key/>
            return
        names, pages = keys.setdefault(key, (set(), set()))
        names.add(name)
        pages.add(page)

    def walk(frame: ET.Element, page: str) -> None:
        for widget in frame:
            kind = widget.tag.removeprefix(NS)
            if kind in ("Next", "Previous"):
                add(widget.findtext(f"{NS}Key"), f"{kind.lower()} page", "anywhere")
            elif kind == "Button":
                function = widget.find(f"{NS}Function")
                name = (
                    widget.findtext(f"{NS}Action")
                    if function is None or function.get("ID") not in functions
                    else functions[function.get("ID")]
                )
                add(widget.findtext(f"{NS}Key"), name, page)
            elif kind == "SpeedDial":
                for source in widget.iterfind(f"{NS}Input[@Key]"):
                    add(source.get("Key"), widget.get("Caption"), page)
            elif kind in ("Frame", "SoloFrame"):
                walk(widget, page)

    # The root frame holds the console; its one child is the multipage frame,
    # and only that frame's children carry the console's page number.
    for console in root.iterfind(f"{NS}VirtualConsole/{NS}Frame/{NS}Frame"):
        for widget in console:
            holder = ET.Element("page")
            holder.append(widget)
            walk(holder, f"page {int(widget.get('Page', '0')) + 1}")
    return keys
