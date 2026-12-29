def add(a, b):
    """Add two numbers."""
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("inputs must be numbers")
    return a + b
