"""Define a distance function, calculate motion, and plot the results."""

import matplotlib.pyplot as plt

from motion.acceleration import calculate_acceleration
from motion.distance import calculate_distance
from motion.table import print_motion_table
from motion.velocity import calculate_velocity


def distance_function(time: float) -> float:
    """Distance in metres for time in seconds: d(t) = t²."""
    return time**2


def main() -> None:
    times = [step / 10 for step in range(101)]
    table_times = [float(time) for time in range(11)]

    distances = [calculate_distance(distance_function, time) for time in times]
    velocities = [calculate_velocity(distance_function, time) for time in times]
    accelerations =\
        [round(calculate_acceleration(distance_function, time), 10) for time in times]

    # back slash is used to break the line for better readability
    table_distances =\
        [calculate_distance(distance_function, time) for time in table_times]

    table_velocities =\
        [calculate_velocity(distance_function, time) for time in table_times]

    table_accelerations =\
        [round(calculate_acceleration(distance_function, time), 10) for time in table_times]

    print_motion_table(
        table_times,
        table_distances,
        table_velocities,
        table_accelerations,
    )

    fig, axes = plt.subplots(3, 1, sharex=True, figsize=(8, 8))
    series = (
        (distances, "Distance (m)"),
        (velocities, "Velocity (m/s)"),
        (accelerations, "Acceleration (m/s²)"),
    )

    for axis, (values, label) in zip(axes, series):
        axis.plot(times, values)
        axis.set_ylabel(label)
        axis.grid(True)

    axes[-1].set_xlabel("Time (s)")
    fig.suptitle("Motion when distance d(t) = t²")
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
