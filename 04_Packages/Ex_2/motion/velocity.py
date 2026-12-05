"""Calculate velocity from a distance function."""

from collections.abc import Callable


def calculate_velocity(
    distance_function: Callable[[float], float],
    time: float,
    step: float = 1e-3,
) -> float:
    """Approximate the derivative of distance using a central difference."""
    if step <= 0:
        raise ValueError("step must be greater than zero")

    return (
        distance_function(time + step) - distance_function(time - step)
    ) / (2 * step)
