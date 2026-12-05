
"""Print motion values in a formatted table."""
from collections.abc import Sequence  # Type hint for ordered, list-like inputs.


def print_motion_table(
    times: Sequence[float],
    distances: Sequence[float],
    velocities: Sequence[float],
    accelerations: Sequence[float],
) -> None:

    """Print one row for each time, requiring matching sequence lengths."""
    if not (len(times) == len(distances) == len(velocities) == len(accelerations)):
        raise ValueError(
            "times and motion value sequences must have equal lengths"
        )

    header = (
        f"{'Time (s)':>8} | {'Distance (m)':>12} | "
        f"{'Velocity (m/s)':>14} | {'Acceleration (m/s²)':>20}"
    )
    print(header)
    print("-" * 66)

    for time, distance, velocity, acceleration in zip(
        times, distances, velocities, accelerations
    ):
        print(
            f"{time:8.1f} | {distance:12.2f} | {velocity:14.2f} | "
            f"{acceleration:20.2f}"
        )
