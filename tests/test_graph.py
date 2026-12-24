import pytest

from application.graph import Graph
from domain.models import Item


def make_item(code: str, uses: tuple[str, ...] = ()) -> Item:
    """Create a simple item for graph tests."""
    kind = "postulate" if not uses else "proposition"
    return Item(code=code, title=f"Title {code}", kind=kind, text=f"Text {code}", uses=uses)


def test_add_get_and_all_items() -> None:
    """Add items, fetch them by code, and list all items."""
    graph = Graph()
    p1 = make_item("P1")
    p2 = make_item("P2")

    graph.add(p1)
    graph.add(p2)

    assert graph.get("P1") == p1
    assert graph.get("P2") == p2
    assert graph.all_items() == [p1, p2]


def test_duplicate_add_raises_value_error() -> None:
    """Reject adding two items with the same code."""
    graph = Graph()
    graph.add(make_item("P1"))

    with pytest.raises(ValueError, match="already exists"):
        graph.add(make_item("P1"))


def test_missing_get_raises_key_error() -> None:
    """Raise KeyError when asking for a code that is not in the graph."""
    graph = Graph()

    with pytest.raises(KeyError, match="not found"):
        graph.get("P9")


def test_used_by_returns_dependents() -> None:
    """Return all item codes that depend on the given code."""
    graph = Graph()
    graph.add(make_item("P1"))
    graph.add(make_item("P2"))
    graph.add(make_item("I.1", ("P1", "P2")))
    graph.add(make_item("I.2", ("P1",)))

    assert graph.used_by("P1") == ["I.1", "I.2"]
    assert graph.used_by("P2") == ["I.1"]
    assert graph.used_by("I.2") == []


def test_check_missing_dependency_raises() -> None:
    """Fail check when an item uses a code that does not exist."""
    graph = Graph()
    graph.add(make_item("I.1", ("P1",)))

    with pytest.raises(ValueError, match="missing item"):
        graph.check()


def test_check_cycle_raises() -> None:
    """Fail check when items depend on each other in a cycle."""
    graph = Graph()
    graph.add(make_item("A", ("B",)))
    graph.add(make_item("B", ("A",)))

    with pytest.raises(ValueError, match="Cycle"):
        graph.check()


def test_levels_computes_depths() -> None:
    """Compute depth 0 for base items and 1 + max dependency level otherwise."""
    graph = Graph()
    graph.add(make_item("I.2", ("P1", "I.1")))
    graph.add(make_item("I.1", ("P1", "P2")))
    graph.add(make_item("P1"))
    graph.add(make_item("P2"))

    assert graph.levels() == {"P1": 0, "P2": 0, "I.1": 1, "I.2": 2}


def test_order_puts_dependencies_first() -> None:
    """Return item codes with every dependency placed before its user."""
    graph = Graph()
    graph.add(make_item("I.2", ("P1", "I.1")))
    graph.add(make_item("I.1", ("P1", "P2")))
    graph.add(make_item("P1"))
    graph.add(make_item("P2"))

    ordered = graph.order()

    assert set(ordered) == {"P1", "P2", "I.1", "I.2"}
    assert ordered.index("P1") < ordered.index("I.1")
    assert ordered.index("P2") < ordered.index("I.1")
    assert ordered.index("P1") < ordered.index("I.2")
    assert ordered.index("I.1") < ordered.index("I.2")
