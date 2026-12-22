
from __future__ import annotations

import math

from math_engine.geometry import Point, Vec
from math_engine.validation import EPS, check_positive


def circle_cross(
    c1: Point, r1: float, c2: Point, r2: float
) -> tuple[Point, Point]:
    """Find the two points where circles (c1, r1) and (c2, r2) meet."""
    rad1 = check_positive(r1, "r1")
    rad2 = check_positive(r2, "r2")
    gap = c1.dist(c2)

    if gap <= EPS:
        raise ValueError("Circles have the same center.")
    if gap > rad1 + rad2 + EPS:
        raise ValueError("Circles are too far apart to meet.")
    if gap < abs(rad1 - rad2) - EPS:
        raise ValueError("One circle is inside the other.")

    along = (rad1 * rad1 - rad2 * rad2 + gap * gap) / (2.0 * gap)
    height_sq = max(0.0, rad1 * rad1 - along * along)
    height = math.sqrt(height_sq)

    step = Vec(c2.x - c1.x, c2.y - c1.y).unit()
    side = step.turn_left()
    mid = c1.move(step.dx * along, step.dy * along)

    p1 = mid.move(side.dx * height, side.dy * height)
    p2 = mid.move(-side.dx * height, -side.dy * height)
    return p1, p2


def triangle_top(a: Point, b: Point) -> Point:
    """Find the top point of an equilateral triangle on segment a-b."""
    side = check_positive(a.dist(b), "side")
    top, _ = circle_cross(a, side, b, side)
    return top


def step_along(start: Point, end: Point, dist: float) -> Point:
    """Move dist units from start toward end."""
    size = check_positive(dist, "dist")
    way = Vec(end.x - start.x, end.y - start.y).unit()
    move = way.scale(size)
    return start.move(move.dx, move.dy)
