
from dataclasses import dataclass

ITEM_KINDS: tuple[str, ...] = ("postulate", "proposition")
SHAPE_KINDS: tuple[str, ...] = ("point", "line", "circle", "arc", "label")


def _clean_text(value: str, name: str) -> str:
    """Strip whitespace and make sure value is not empty."""
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{name} cannot be empty.")
    return cleaned


@dataclass(frozen=True)
class Item:
    """A Euclid postulate or proposition."""

    code: str
    title: str
    kind: str
    text: str
    uses: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        """Clean and check all item fields."""
        code = _clean_text(self.code, "code")
        title = _clean_text(self.title, "title")
        kind = _clean_text(self.kind, "kind")
        if kind not in ITEM_KINDS:
            raise ValueError(f"kind must be one of {ITEM_KINDS}, got {kind!r}.")
        text = _clean_text(self.text, "text")
        uses = tuple(_clean_text(entry, "uses entry") for entry in self.uses)

        object.__setattr__(self, "code", code)
        object.__setattr__(self, "title", title)
        object.__setattr__(self, "kind", kind)
        object.__setattr__(self, "text", text)
        object.__setattr__(self, "uses", uses)


@dataclass(frozen=True)
class Shape:
    """A drawing element shown in a proof step."""

    kind: str
    props: dict[str, object]

    def __post_init__(self) -> None:
        """Check that kind is allowed and props is a non-empty dict."""
        kind = _clean_text(self.kind, "kind")
        if kind not in SHAPE_KINDS:
            raise ValueError(f"kind must be one of {SHAPE_KINDS}, got {kind!r}.")
        if not isinstance(self.props, dict) or not self.props:
            raise ValueError("props must be a non-empty dict.")

        object.__setattr__(self, "kind", kind)


@dataclass(frozen=True)
class Step:
    """One step in a proof with its note and shapes."""

    note: str
    shapes: tuple[Shape, ...] = ()

    def __post_init__(self) -> None:
        """Clean and check the step note."""
        object.__setattr__(self, "note", _clean_text(self.note, "note"))
