from application.graph import Graph
from domain.models import Item, Shape, Step
from math_engine.constructions import step_along, triangle_top
from math_engine.geometry import Point


def build_graph() -> Graph:
    """Create a proof graph with Euclid postulates and propositions."""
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
            code="P4",
            title="Right angles are equal",
            kind="postulate",
            text="All right angles are equal to one another.",
        )
    )
    graph.add(
        Item(
            code="P5",
            title="Parallel postulate",
            kind="postulate",
            text="If a straight line falling on two straight lines makes the interior angles on the same side less than two right angles, the two straight lines meet on that side.",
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
    graph.add(
        Item(
            code="I.2",
            title="Copy a line segment",
            kind="proposition",
            text="Place a straight line equal to a given straight line with one end at a given point.",
            uses=("P1", "P2", "P3", "I.1"),
        )
    )
    graph.add(
        Item(
            code="I.3",
            title="Cut off equal segment",
            kind="proposition",
            text="From the greater of two given unequal straight lines, cut off a straight line equal to the less.",
            uses=("P3", "I.2"),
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

    p_top = Point(0.0, 3.0)
    p_left = Point(-2.0, 0.0)
    p_right = Point(3.0, 0.0)
    p_end = Point(6.0, 0.0)

    pt_top = Shape("point", {"x": p_top.x, "y": p_top.y})
    pt_left = Shape("point", {"x": p_left.x, "y": p_left.y})
    pt_right = Shape("point", {"x": p_right.x, "y": p_right.y})
    pt_end = Shape("point", {"x": p_end.x, "y": p_end.y})

    lbl_top = Shape("label", {"x": p_top.x, "y": p_top.y, "text": "A"})
    lbl_left = Shape("label", {"x": p_left.x, "y": p_left.y, "text": "B"})
    lbl_right = Shape("label", {"x1": None} if False else {"x": p_right.x, "y": p_right.y, "text": "C"})
    lbl_end = Shape("label", {"x": p_end.x, "y": p_end.y, "text": "D"})

    seg_bc_i2 = Shape("line", {"x1": p_left.x, "y1": p_left.y, "x2": p_right.x, "y2": p_right.y})
    seg_ab_i2 = Shape("line", {"x1": p_top.x, "y1": p_top.y, "x2": p_left.x, "y2": p_left.y})
    seg_ext_i2 = Shape("line", {"x1": p_left.x, "y1": p_left.y, "x2": p_end.x, "y2": p_end.y})
    circle_c_i2 = Shape("circle", {"cx": p_right.x, "cy": p_right.y, "r": 5.0})

    p_long_a = Point(0.0, 0.0)
    p_long_b = Point(6.0, 0.0)
    p_short_c = Point(0.0, -2.5)
    p_short_d = Point(2.5, -2.5)
    p_cut_e = Point(2.5, 0.0)

    pt_la = Shape("point", {"x": p_long_a.x, "y": p_long_a.y})
    pt_lb = Shape("point", {"x": p_long_b.x, "y": p_long_b.y})
    pt_sc = Shape("point", {"x": p_short_c.x, "y": p_short_c.y})
    pt_sd = Shape("point", {"x": p_short_d.x, "y": p_short_d.y})
    pt_ce = Shape("point", {"x": p_cut_e.x, "y": p_cut_e.y})

    lbl_la = Shape("label", {"x": p_long_a.x, "y": p_long_a.y, "text": "A"})
    lbl_lb = Shape("label", {"x": p_long_b.x, "y": p_long_b.y, "text": "B"})
    lbl_sc = Shape("label", {"x": p_short_c.x, "y": p_short_c.y, "text": "C"})
    lbl_sd = Shape("label", {"x": p_short_d.x, "y": p_short_d.y, "text": "D"})
    lbl_ce = Shape("label", {"x": p_cut_e.x, "y": p_cut_e.y, "text": "E"})

    seg_ab_i3 = Shape("line", {"x1": p_long_a.x, "y1": p_long_a.y, "x2": p_long_b.x, "y2": p_long_b.y})
    seg_cd_i3 = Shape("line", {"x1": p_short_c.x, "y1": p_short_c.y, "x2": p_short_d.x, "y2": p_short_d.y})
    circle_a_i3 = Shape("circle", {"cx": p_long_a.x, "cy": p_long_a.y, "r": 2.5})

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
        "P4": (
            Step("Draw two perpendicular segments meeting at a right angle.", (
                Shape("point", {"x": 0.0, "y": 0.0}),
                Shape("point", {"x": 4.0, "y": 0.0}),
                Shape("point", {"x": 0.0, "y": 4.0}),
                Shape("line", {"x1": 0.0, "y1": 0.0, "x2": 4.0, "y2": 0.0}),
                Shape("line", {"x1": 0.0, "y1": 0.0, "x2": 0.0, "y2": 4.0}),
                Shape("label", {"x": 0.0, "y": 0.0, "text": "O"}),
                Shape("label", {"x": 4.0, "y": 0.0, "text": "X"}),
                Shape("label", {"x": 0.0, "y": 4.0, "text": "Y"}),
            )),
        ),
        "P5": (
            Step("Draw two lines cut by a transversal line.", (
                Shape("line", {"x1": -3.0, "y1": 1.5, "x2": 4.0, "y2": 0.5}),
                Shape("line", {"x1": -3.0, "y1": -1.5, "x2": 4.0, "y2": -0.5}),
                Shape("line", {"x1": -1.0, "y1": 2.5, "x2": 1.0, "y2": -2.5}),
            )),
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
        "I.2": (
            Step("Start with point A and segment BC.", (pt_top, pt_left, pt_right, lbl_top, lbl_left, lbl_right, seg_bc_i2)),
            Step("Connect A to B and extend past B to D.", (pt_top, pt_left, pt_right, pt_end, lbl_top, lbl_left, lbl_right, lbl_end, seg_bc_i2, seg_ab_i2, seg_ext_i2)),
            Step("Use a circle centered at C to transfer the length onto the ray.", (pt_top, pt_left, pt_right, pt_end, lbl_top, lbl_left, lbl_right, lbl_end, seg_bc_i2, seg_ab_i2, seg_ext_i2, circle_c_i2)),
        ),
        "I.3": (
            Step("Start with longer segment AB and shorter segment CD.", (pt_la, pt_lb, pt_sc, pt_sd, lbl_la, lbl_lb, lbl_sc, lbl_sd, seg_ab_i3, seg_cd_i3)),
            Step("Draw circle at A with radius equal to CD.", (pt_la, pt_lb, pt_sc, pt_sd, lbl_la, lbl_lb, lbl_sc, lbl_sd, seg_ab_i3, seg_cd_i3, circle_a_i3)),
            Step("Mark E on AB where the circle meets AB so AE equals CD.", (pt_la, pt_lb, pt_sc, pt_sd, pt_ce, lbl_la, lbl_lb, lbl_sc, lbl_sd, lbl_ce, seg_ab_i3, seg_cd_i3, circle_a_i3)),
        ),
    }