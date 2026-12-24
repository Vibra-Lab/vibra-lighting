"""A Markdown page as the parser GitHub's rules are written for sees it."""

from collections.abc import Iterator

from markdown_it import MarkdownIt
from markdown_it.token import Token

_PARSER = MarkdownIt("commonmark").enable("table")


def markdown_nodes(page: str) -> Iterator[Token]:
    """Every token in reading order, each block followed by what its text holds."""
    for block in _PARSER.parse(page):
        yield block
        for token in block.children or ():
            yield token
            yield from token.children or ()  # an image's alternative text
