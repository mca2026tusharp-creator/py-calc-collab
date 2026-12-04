"""Core arithmetic operations for Py-Calc Collab.

Contributors add typed, tested operations to this module via Pull Requests.
"""

Number = int | float


def add(x: Number, y: Number) -> Number:
    """Return the arithmetic sum of x and y.

    Example:
        >>> add(12, 8)
        20
    """
    return x + y
