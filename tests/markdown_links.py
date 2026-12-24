"""Every link target a Markdown page writes, outside its code and comments."""

from html.parser import HTMLParser

from markdown_nodes import markdown_nodes


def markdown_links(page: str) -> list[str]:
    links = _HtmlLinks()
    for node in markdown_nodes(page):
        if node.type in ("html_block", "html_inline"):
            links.feed(node.content)
        for name in ("href", "src"):
            if target := node.attrGet(name):
                links.found.append(str(target))
    return links.found


class _HtmlLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.found: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.found += [value for name, value in attrs if name in ("href", "src") and value]
