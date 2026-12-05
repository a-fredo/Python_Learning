# Motion package example

The main file defines the distance function:

```python
def distance_function(time):
    return time**2
```

It then passes that same function to the distance, velocity, and acceleration
modules. The modules calculate values; `main_motion.py` brings them together
and plots the results.

```text
main_motion.py
motion/
    __init__.py
    distance.py
    velocity.py
    acceleration.py
    table.py
```

For this example, `d(t) = t²` metres, where time is in seconds. The exact
relationships are `v(t) = 2t` metres/second and `a(t) = 2` metres/second².
The velocity and acceleration modules approximate the derivatives numerically
using central differences. The main file rounds the acceleration values to
remove insignificant floating-point noise around the expected constant `2`.
`table.py` formats the values at one-second intervals in the console.

## Run

From this folder, with the virtual environment activated:

```powershell
python main_motion.py
```

The only external dependency is Matplotlib, listed in `requirements.txt`.
