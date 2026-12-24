from application.graph import Graph
from domain.models import Item, Shape, Step
from math_engine.constructions import step_along, triangle_top
from math_engine.geometry import Point


def build_graph() -> Graph:
    """Create a proof graph with basic Euclid postulates and Proposition I.1."""
    graph = Graph()
    graph.add(
        Item(
            code="P1",
            title="Draw a straight line",
            kind="postulate",
            text="A straight line can be drawn from any point to any other point.",
        )
    )
    graph.add(
        Item(
            code="P2",
            title="Extend a line",
            kind="postulate",
            text="A finite straight line can be extended continuously in a straight line.",
        )
    )
    graph.add(
        Item(
            code="P3",
            title="Draw a circle",
            kind="postulate",
            text="A circle can be drawn with any center and any radius.",
        )
    )
    graph.add(
        Item(
            code="I.1",
            title="Equilateral triangle",
            kind="proposition",
            text="Construct an equilateral triangle on a given finite straight line.",
            uses=("P1", "P3"),
        )
    )
    return graph


def build_steps() -> dict[str, tuple[Step, ...]]:
    """Return simple drawing steps for each Euclid item."""
    a = Point(0.0, 0.0)
    b = Point(4.0, 0.0)
    c = triangle_top(a, b)
    far = step_along(a, b, 6.0)
    radius = a.dist(b)

    point_a = Shape("point", {"x": a.x, "y": a.y})
    point_b = Shape("point", {"x": b.x, "y": b.y})
    point_c = Shape("point", {"x": c.x, "y": c.y})
    label_a = Shape("label", {"x": a.x, "y": a.y, "text": "A"})
    label_b = Shape("label", {"x": b.x, "y": b.y, "text": "B"})
    label_c = Shape("label", {"x": c.x, "y": c.y, "text": "C"})
    seg_ab = Shape("line", {"x1": a.x, "y1": a.y, "x2": b.x, "y2": b.y})
    seg_ac = Shape("line", {"x1": a.x, "y1": a.y, "x2": c.x, "y2": c.y})
    seg_bc = Shape("line", {"x1": b.x, "y1": b.y, "x2": c.x, "y2": c.y})
    circle_a = Shape("circle", {"cx": a.x, "cy": a.y, "r": radius})
    circle_b = Shape("circle", {"cx": b.x, "cy": b.y, "r": radius})

    return {
        "P1": (
            Step("Pick two points A and B.", (point_a, point_b, label_a, label_b)),
            Step("Join A and B with a straight line.", (point_a, point_b, seg_ab, label_a, label_b)),
        ),
        "P2": (
            Step("Start with segment AB.", (point_a, point_b, seg_ab, label_a, label_b)),
            Step(
                "Extend AB past B to a farther point.",
                (
                    point_a,
                    point_b,
                    Shape("point", {"x": far.x, "y": far.y}),
                    Shape("line", {"x1": a.x, "y1": a.y, "x2": far.x, "y2": far.y}),
                    label_a,
                    label_b,
                ),
            ),
        ),
        "P3": (
            Step("Pick center A and point B on the edge.", (point_a, point_b, label_a, label_b)),
            Step("Draw a circle centered at A with radius AB.", (point_a, point_b, circle_a, label_a, label_b)),
        ),
        "I.1": (
            Step("Start with segment AB.", (point_a, point_b, seg_ab, label_a, label_b)),
            Step("Draw circle at A with radius AB.", (point_a, point_b, seg_ab, circle_a, label_a, label_b)),
            Step(
                "Draw circle at B with radius AB.",
                (point_a, point_b, seg_ab, circle_a, circle_b, label_a, label_b),
            ),
            Step(
                "Mark point C where the two circles meet.",
                (point_a, point_b, point_c, seg_ab, circle_a, circle_b, label_a, label_b, label_c),
            ),
            Step(
                "Join AC and BC to form equilateral triangle ABC.",
                (point_a, point_b, point_c, seg_ab, seg_ac, seg_bc, label_a, label_b, label_c),
            ),
        ),
    }
