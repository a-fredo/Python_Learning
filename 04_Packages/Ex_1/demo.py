# demo.py is outside the package and imports code from package_demo.

# Import the whole package.
import package_demo

# Import individual modules from the package.
from package_demo import greetings
from package_demo import math_tools

# Names exported in package_demo/__init__.py can be used directly.
print(package_demo.say_hello("Learner"))

# This uses a function from the greetings module.
print(greetings.say_hello("Python"))

# These use functions from the math_tools module.
print("2 + 3 =", math_tools.add(2, 3))
print("2 * 3 =", math_tools.multiply(2, 3))
