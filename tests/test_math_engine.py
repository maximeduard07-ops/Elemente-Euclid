from dataclasses import FrozenInstanceError
import math

import pytest

from math_engine.constructions import circle_cross, step_along, triangle_top
from math_engine.geometry import Point, Vec
from math_engine.validation import EPS, check_number, check_positive


def test_check_number_ok() -> None:
    """Accept finite integers and floats."""
    assert check_number(3, "x") == 3.0
    assert check_number(-2.5) == -2.5


def test_check_number_bad() -> None:
    """Reject NaN and infinite values."""
    with pytest.raises(ValueError, match="finite"):
        check_number(math.nan, "a")
    with pytest.raises(ValueError, match="finite"):
        check_number(math.inf, "b")
    with pytest.raises(ValueError, match="finite"):
        check_number(-math.inf, "c")


def test_check_positive_ok() -> None:
    """Accept finite values strictly greater than EPS."""
    assert check_positive(2.0, "r") == 2.0


def test_check_positive_bad() -> None:
    """Reject zero, negative, tiny, and non-finite values."""
    with pytest.raises(ValueError, match="positive"):
        check_positive(0.0, "r")
    with pytest.raises(ValueError, match="positive"):
        check_positive(-1.0, "r")
    with pytest.raises(ValueError, match="positive"):
        check_positive(EPS / 2.0, "r")
    with pytest.raises(ValueError, match="finite"):
        check_positive(math.nan, "r")
    with pytest.raises(ValueError, match="finite"):
        check_positive(math.inf, "r")


def test_point_is_frozen_and_checks_inputs() -> None:
    """Ensure Point is immutable and rejects non-finite coordinates."""
    p = Point(1, 2)
    assert p.x == 1.0
    assert p.y == 2.0

    with pytest.raises(FrozenInstanceError):
        setattr(p, "x", 5.0)
    with pytest.raises(ValueError, match="finite"):
        Point(math.nan, 0.0)
    with pytest.raises(ValueError, match="finite"):
        Point(0.0, math.inf)


def test_point_dist_mid_and_move() -> None:
    """Check Point distance, midpoint, and translation methods."""
    a = Point(0.0, 0.0)
    b = Point(3.0, 4.0)

    assert math.isclose(a.dist(b), 5.0, abs_tol=EPS)
    assert a.mid(b) == Point(1.5, 2.0)
    assert a.move(2.0, -1.0) == Point(2.0, -1.0)

    with pytest.raises(ValueError, match="finite"):
        a.move(math.nan, 0.0)
    with pytest.raises(ValueError, match="finite"):
        a.move(0.0, math.inf)


def test_vec_is_frozen_and_checks_inputs() -> None:
    """Ensure Vec is immutable and rejects non-finite components."""
    v = Vec(3, 4)
    assert v.dx == 3.0
    assert v.dy == 4.0

    with pytest.raises(FrozenInstanceError):
        setattr(v, "dx", 1.0)
    with pytest.raises(ValueError, match="finite"):
        Vec(math.inf, 1.0)
    with pytest.raises(ValueError, match="finite"):
        Vec(1.0, math.nan)


def test_vec_length_dot_and_scale() -> None:
    """Check Vec length, dot product, and scaling."""
    v = Vec(3.0, 4.0)
    assert math.isclose(v.length(), 5.0, abs_tol=EPS)
    assert math.isclose(v.dot(Vec(2.0, -1.0)), 2.0, abs_tol=EPS)
    assert v.scale(2.0) == Vec(6.0, 8.0)

    with pytest.raises(ValueError, match="finite"):
        v.scale(math.nan)


def test_vec_unit_and_turns() -> None:
    """Check Vec normalization and rotation methods."""
    v = Vec(3.0, 4.0)
    u = v.unit()
    assert math.isclose(u.length(), 1.0, abs_tol=EPS)
    assert math.isclose(u.dx, 0.6, abs_tol=EPS)
    assert math.isclose(u.dy, 0.8, abs_tol=EPS)

    left = v.turn_left()
    assert left == Vec(-4.0, 3.0)
    assert math.isclose(v.dot(left), 0.0, abs_tol=EPS)

    turned = Vec(1.0, 0.0).turn_angle(math.pi / 2.0)
    assert math.isclose(turned.dx, 0.0, abs_tol=EPS)
    assert math.isclose(turned.dy, 1.0, abs_tol=EPS)

    with pytest.raises(ValueError, match="zero length"):
        Vec(0.0, 0.0).unit()
    with pytest.raises(ValueError, match="finite"):
        v.turn_angle(math.inf)


def test_circle_cross_two_points() -> None:
    """Find two symmetric intersection points of overlapping circles."""
    p1, p2 = circle_cross(Point(0.0, 0.0), 2.0, Point(2.0, 0.0), 2.0)
    assert math.isclose(p1.x, 1.0, abs_tol=EPS)
    assert math.isclose(p1.y, math.sqrt(3.0), abs_tol=EPS)
    assert math.isclose(p2.x, 1.0, abs_tol=EPS)
    assert math.isclose(p2.y, -math.sqrt(3.0), abs_tol=EPS)


def test_circle_cross_touching() -> None:
    """Handle externally tangent circles."""
    p1, p2 = circle_cross(Point(0.0, 0.0), 3.0, Point(5.0, 0.0), 2.0)
    assert math.isclose(p1.x, 3.0, abs_tol=EPS)
    assert math.isclose(p1.y, 0.0, abs_tol=EPS)
    assert math.isclose(p2.x, 3.0, abs_tol=EPS)
    assert math.isclose(p2.y, 0.0, abs_tol=EPS)


def test_circle_cross_bad() -> None:
    """Reject invalid radii, concentric circles, and non-meeting circles."""
    a = Point(0.0, 0.0)
    b = Point(1.0, 0.0)

    with pytest.raises(ValueError, match="positive"):
        circle_cross(a, 0.0, b, 1.0)
    with pytest.raises(ValueError, match="positive"):
        circle_cross(a, 1.0, b, -2.0)
    with pytest.raises(ValueError, match="same center"):
        circle_cross(a, 2.0, a, 2.0)
    with pytest.raises(ValueError, match="too far apart"):
        circle_cross(a, 1.0, Point(5.0, 0.0), 1.0)
    with pytest.raises(ValueError, match="inside the other"):
        circle_cross(a, 5.0, Point(1.0, 0.0), 1.0)


def test_triangle_top_ok() -> None:
    """Build an equilateral triangle apex equidistant from both base points."""
    a = Point(0.0, 0.0)
    b = Point(4.0, 0.0)
    top = triangle_top(a, b)

    assert math.isclose(a.dist(top), 4.0, abs_tol=EPS)
    assert math.isclose(b.dist(top), 4.0, abs_tol=EPS)
    assert math.isclose(top.x, 2.0, abs_tol=EPS)
    assert math.isclose(top.y, 2.0 * math.sqrt(3.0), abs_tol=EPS)


def test_triangle_top_same_points() -> None:
    """Reject coincident points for equilateral triangle construction."""
    p = Point(2.0, 3.0)
    with pytest.raises(ValueError, match="positive"):
        triangle_top(p, p)


def test_step_along_ok() -> None:
    """Move a positive distance along the ray from start through end."""
    start = Point(1.0, 1.0)
    end = Point(4.0, 5.0)
    spot = step_along(start, end, 10.0)

    assert math.isclose(spot.x, 7.0, abs_tol=EPS)
    assert math.isclose(spot.y, 9.0, abs_tol=EPS)
    assert math.isclose(start.dist(spot), 10.0, abs_tol=EPS)


def test_step_along_bad() -> None:
    """Reject non-positive distance and zero-length ray direction."""
    a = Point(0.0, 0.0)
    b = Point(1.0, 0.0)

    with pytest.raises(ValueError, match="positive"):
        step_along(a, b, 0.0)
    with pytest.raises(ValueError, match="zero length"):
        step_along(a, a, 5.0)
