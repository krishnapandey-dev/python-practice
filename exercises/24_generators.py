"""Practice: Iterators and generators."""

def fibonacci(count):
    a, b = 0, 1
    for _ in range(count):
        yield a
        a, b = b, a + b

assert list(fibonacci(7)) == [0, 1, 1, 2, 3, 5, 8]
assert list(fibonacci(0)) == []
iterator = iter([10, 20])
assert next(iterator) == 10 and next(iterator) == 20
assert next(iterator, None) is None

print("PASS: Iterators and generators")
