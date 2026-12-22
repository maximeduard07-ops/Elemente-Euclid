
import math

EPS: float = 1e-9


def check_number(value: float, name: str = "value") -> float:
    """Return value as a float if it is finite."""
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number, got {value}.")
    return float(value)


def check_positive(value: float, name: str = "value") -> float:
    """Return value as a float if it is finite and greater than EPS."""
    num = check_number(value, name)
    if num <= EPS:
        raise ValueError(f"{name} must be positive (> {EPS}), got {value}.")
    return num
