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


def subtract(x: Number, y: Number) -> Number:
    """Return the arithmetic difference x - y.

    Example:
        >>> subtract(15, 6)
        9
    """
    return x - y


def multiply(x: Number, y: Number) -> Number:
    """Return the product x * y.

    Example:
        >>> multiply(4, 5)
        20
    """
    return x * y


def divide(x: Number, y: Number) -> Number:
    """Return the quotient x / y, raising ValueError if y is zero.

    Example:
        >>> divide(18, 3)
        6.0
    """
    if y == 0:
        raise ValueError("Divisor y must not be zero")
    return x / y
