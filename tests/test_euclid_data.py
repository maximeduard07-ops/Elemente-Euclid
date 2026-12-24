import math

from application.euclid_data import build_graph, build_steps
from math_engine.geometry import Point
from math_engine.validation import EPS


def test_build_graph_is_valid() -> None:
    """Check that the built graph passes dependency validation."""
    graph = build_graph()
    graph.check()

    codes = [item.code for item in graph.all_items()]
    assert codes == ["P1", "P2", "P3", "I.1"]


def test_build_graph_items_and_uses() -> None:
    """Verify expected postulates, proposition I.1, and its dependencies."""
    graph = build_graph()

    assert graph.get("P1").kind == "postulate"
    assert graph.get("P2").kind == "postulate"
    assert graph.get("P3").kind == "postulate"
    prop = graph.get("I.1")
    assert prop.kind == "proposition"
    assert prop.uses == ("P1", "P3")
    assert graph.levels() == {"P1": 0, "P2": 0, "P3": 0, "I.1": 1}


def test_build_steps_cover_all_items() -> None:
    """Ensure every item in the graph has non-empty drawing steps."""
    graph = build_graph()
    steps_by_code = build_steps()

    for item in graph.all_items():
        assert item.code in steps_by_code
        assert len(steps_by_code[item.code]) > 0


def test_i1_top_point_forms_equilateral_triangle() -> None:
    """Verify the constructed point C in I.1 is equidistant from A and B."""
    steps = build_steps()["I.1"]
    point_shapes = [s for s in steps[3].shapes if s.kind == "point"]
    assert len(point_shapes) == 3

    a = Point(float(point_shapes[0].props["x"]), float(point_shapes[0].props["y"]))
    b = Point(float(point_shapes[1].props["x"]), float(point_shapes[1].props["y"]))
    c = Point(float(point_shapes[2].props["x"]), float(point_shapes[2].props["y"]))

    side = a.dist(b)
    assert math.isclose(a.dist(c), side, abs_tol=EPS)
    assert math.isclose(b.dist(c), side, abs_tol=EPS)
