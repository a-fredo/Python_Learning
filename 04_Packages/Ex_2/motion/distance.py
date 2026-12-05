"""Evaluate a distance function at a given time."""

from collections.abc import Callable


def calculate_distance(
    distance_function: Callable[[float], float],
    time: float,
) -> float:
    """Return the distance function's value at time."""
    return distance_function(time)
