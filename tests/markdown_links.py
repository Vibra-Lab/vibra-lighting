"""Every link target a Markdown page writes, outside its code and comments."""

import re

from markdown_prose import markdown_prose

_NOT_TEXT = re.compile(r"<!--.*?-->|(`+)(?!`).*?(?<!`)\1(?!`)", re.S)
_TARGET = r"(?:<([^<>\n]*)>|((?:[^()\s<]|\([^()\s]*\))(?:[^()\s]|\([^()\s]*\))*))"
_TITLE = r"""(?:\s+(?:"[^"]*"|'[^']*'))?"""
_INLINE = re.compile(rf"\]\(\s*{_TARGET}{_TITLE}\s*\)")
_REFERENCE = re.compile(rf"^ {{0,3}}\[[^\]]+\]:\s*{_TARGET}", re.M)
_HTML = re.compile(r"""<(?:a|img)\b[^>]*?\b(?:href|src)=["']([^"']*)["']""", re.I)


def markdown_links(page: str) -> list[str]:
    text = _NOT_TEXT.sub("code", "\n".join(markdown_prose(page)))
    written = [*_INLINE.findall(text), *_REFERENCE.findall(text)]
    return [angled or bare for angled, bare in written] + _HTML.findall(text)
