"""Practice: Decorators and function metadata."""

from functools import wraps

def count_calls(function):
    @wraps(function)
    def wrapped(*args, **kwargs):
        wrapped.calls += 1
        return function(*args, **kwargs)
    wrapped.calls = 0
    return wrapped

@count_calls
def square(value):
    return value * value

assert square(3) == 9 and square(value=4) == 16
assert square.calls == 2 and square.__name__ == "square"

print("PASS: Decorators and function metadata")
