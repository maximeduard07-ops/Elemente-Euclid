import math

from application.euclid_data import build_graph, build_steps
from math_engine.geometry import Point
from math_engine.validation import EPS


def test_build_graph_is_valid() -> None:
    """Check that the built graph passes dependency validation."""
    graph = build_graph()
    graph.check()

    codes = [item.code for item in graph.all_items()]
    assert codes == ["P1", "P2", "P3", "P4", "P5", "I.1", "I.2", "I.3"]


def test_build_graph_items_and_uses() -> None:
    """Verify postulates P1-P5, propositions I.1-I.3, uses, and levels."""
    graph = build_graph()

    for code in ("P1", "P2", "P3", "P4", "P5"):
        assert graph.get(code).kind == "postulate"
        assert graph.get(code).uses == ()

    assert graph.get("I.1").kind == "proposition"
    assert graph.get("I.1").uses == ("P1", "P3")
    assert graph.get("I.2").kind == "proposition"
    assert graph.get("I.2").uses == ("P1", "P2", "P3", "I.1")
    assert graph.get("I.3").kind == "proposition"
    assert graph.get("I.3").uses == ("P3", "I.2")
    assert graph.levels() == {
        "P1": 0,
        "P2": 0,
        "P3": 0,
        "P4": 0,
        "P5": 0,
        "I.1": 1,
        "I.2": 2,
        "I.3": 3,
    }


def test_build_graph_order_respects_dependencies() -> None:
    """Verify graph order places every dependency before items that use it."""
    graph = build_graph()
    ordered = graph.order()

    assert set(ordered) == {"P1", "P2", "P3", "P4", "P5", "I.1", "I.2", "I.3"}
    assert ordered.index("P1") < ordered.index("I.1")
    assert ordered.index("P3") < ordered.index("I.1")
    assert ordered.index("I.1") < ordered.index("I.2")
    assert ordered.index("P2") < ordered.index("I.2")
    assert ordered.index("I.2") < ordered.index("I.3")


def test_build_steps_cover_all_items() -> None:
    """Ensure every item in the graph has non-empty drawing steps."""
    graph = build_graph()
    steps_by_code = build_steps()

    for item in graph.all_items():
        steps = steps_by_code[item.code]
        assert len(steps) > 0
        for step in steps:
            assert len(step.note) > 0
            assert len(step.shapes) > 0


def test_build_steps_expected_counts() -> None:
    """Verify expected number of steps for postulates and propositions."""
    steps_by_code = build_steps()

    assert len(steps_by_code["P1"]) == 2
    assert len(steps_by_code["P2"]) == 2
    assert len(steps_by_code["P3"]) == 2
    assert len(steps_by_code["P4"]) == 1
    assert len(steps_by_code["P5"]) == 1
    assert len(steps_by_code["I.1"]) == 5
    assert len(steps_by_code["I.2"]) == 3
    assert len(steps_by_code["I.3"]) == 3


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


def test_i3_cut_point_matches_short_segment() -> None:
    """Verify point E in I.3 cuts segment AE equal to CD."""
    steps = build_steps()["I.3"]
    points = [s for s in steps[2].shapes if s.kind == "point"]
    assert len(points) == 5

    a = Point(float(points[0].props["x"]), float(points[0].props["y"]))
    c = Point(float(points[2].props["x"]), float(points[2].props["y"]))
    d = Point(float(points[3].props["x"]), float(points[3].props["y"]))
    e = Point(float(points[4].props["x"]), float(points[4].props["y"]))

    assert math.isclose(a.dist(e), c.dist(d), abs_tol=EPS)
