# This file tells Python that "package_demo" is a package.
# You can also export commonly used names here for easier imports.

from .greetings import say_hello
from .math_tools import add, multiply

# __all__ defines the names intended for `from package_demo import *`.
__all__ = ["say_hello", "add", "multiply"]
