"""Calculate acceleration from a distance function."""

from collections.abc import Callable


def calculate_acceleration(
    distance_function: Callable[[float], float],
    time: float,
    step: float = 1e-1,
) -> float:
    """Approximate the second derivative of distance using a central difference."""
    if step <= 0:
        raise ValueError("step must be greater than zero")

    return (
        distance_function(time + step)
        - 2 * distance_function(time)
        + distance_function(time - step)
    ) / step**2
