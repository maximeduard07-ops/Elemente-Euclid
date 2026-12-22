
from __future__ import annotations

from dataclasses import dataclass
import math

from math_engine.validation import EPS, check_number


@dataclass(frozen=True)
class Point:
    """Immutable 2D point."""

    x: float
    y: float

    def __post_init__(self) -> None:
        """Check that x and y are finite numbers."""
        object.__setattr__(self, "x", check_number(self.x, "x"))
        object.__setattr__(self, "y", check_number(self.y, "y"))

    def dist(self, other: Point) -> float:
        """Return the distance to other."""
        return math.hypot(other.x - self.x, other.y - self.y)

    def mid(self, other: Point) -> Point:
        """Return the point halfway between this point and other."""
        return Point((self.x + other.x) / 2.0, (self.y + other.y) / 2.0)

    def move(self, dx: float, dy: float) -> Point:
        """Return a new point shifted by dx and dy."""
        return Point(self.x + check_number(dx, "dx"), self.y + check_number(dy, "dy"))


@dataclass(frozen=True)
class Vec:
    """Immutable 2D vector."""

    dx: float
    dy: float

    def __post_init__(self) -> None:
        """Check that dx and dy are finite numbers."""
        object.__setattr__(self, "dx", check_number(self.dx, "dx"))
        object.__setattr__(self, "dy", check_number(self.dy, "dy"))

    def length(self) -> float:
        """Return the length of this vector."""
        return math.hypot(self.dx, self.dy)

    def dot(self, other: Vec) -> float:
        """Return the dot product with other."""
        return self.dx * other.dx + self.dy * other.dy

    def scale(self, factor: float) -> Vec:
        """Return this vector multiplied by factor."""
        k = check_number(factor, "factor")
        return Vec(self.dx * k, self.dy * k)

    def unit(self) -> Vec:
        """Return a vector of length 1 pointing the same way."""
        size = self.length()
        if size <= EPS:
            raise ValueError("Cannot make a unit vector from zero length.")
        return Vec(self.dx / size, self.dy / size)

    def turn_left(self) -> Vec:
        """Return this vector turned 90 degrees left."""
        return Vec(-self.dy, self.dx)

    def turn_angle(self, angle: float) -> Vec:
        """Return this vector turned left by angle radians."""
        rad = check_number(angle, "angle")
        c = math.cos(rad)
        s = math.sin(rad)
        return Vec(self.dx * c - self.dy * s, self.dx * s + self.dy * c)
