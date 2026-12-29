def add(a, b):
    for value in (a, b):
        if not isinstance(value, (int, float)):
            raise TypeError("inputs must be numbers")
    return a + b
