"""Reusable standard-library HTML parsing helpers for generated-site tests."""

from dataclasses import dataclass
from html.parser import HTMLParser

LANDMARK_TAGS = frozenset({"aside", "footer", "header", "main", "nav"})
LANDMARK_ROLES = frozenset(
    {
        "banner",
        "complementary",
        "contentinfo",
        "form",
        "main",
        "navigation",
        "region",
        "search",
    }
)


@dataclass(frozen=True)
class HTMLElement:
    """A start tag, its attributes, and its one-based source line."""

    tag: str
    attributes: dict[str, str | None]
    line: int

    def get(self, name, default=None):
        return self.attributes.get(name, default)


class SiteHTMLParser(HTMLParser):
    """Collect elements needed by static HTML contract tests."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.elements = []

    def _record(self, tag, attrs):
        self.elements.append(
            HTMLElement(tag=tag, attributes=dict(attrs), line=self.getpos()[0])
        )

    def handle_starttag(self, tag, attrs):
        self._record(tag, attrs)

    def handle_startendtag(self, tag, attrs):
        self._record(tag, attrs)

    def _by_tag(self, tag):
        return [element for element in self.elements if element.tag == tag]

    @property
    def links(self):
        return self._by_tag("a")

    @property
    def ids(self):
        """Return IDs in document order, retaining duplicates for diagnostics."""
        return [
            element.attributes["id"]
            for element in self.elements
            if element.attributes.get("id")
        ]

    @property
    def landmarks(self):
        elements = []
        for element in self.elements:
            roles = (element.get("role") or "").lower().split()
            if element.tag in LANDMARK_TAGS or any(
                role in LANDMARK_ROLES for role in roles
            ):
                elements.append(element)
        return elements

    @property
    def scripts(self):
        return self._by_tag("script")

    @property
    def images(self):
        return self._by_tag("img")

    def with_attribute(self, name, value=None):
        """Find elements by attribute presence, or by an exact value."""
        if value is None:
            return [element for element in self.elements if name in element.attributes]
        return [element for element in self.elements if element.get(name) == value]


def parse_html(source):
    """Parse an HTML document into a reusable element index."""
    parser = SiteHTMLParser()
    parser.feed(source)
    parser.close()
    return parser
