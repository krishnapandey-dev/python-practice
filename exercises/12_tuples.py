"""Practice: Tuples unpacking and enumerate."""

point = (3, 4)
x, y = point
assert x * x + y * y == 25
first, *middle, last = range(5)
assert (first, middle, last) == (0, [1, 2, 3], 4)
assert list(enumerate(["a", "b"], start=1)) == [(1, "a"), (2, "b")]
assert list(zip([1, 2], ["a", "b"])) == [(1, "a"), (2, "b")]

print("PASS: Tuples unpacking and enumerate")
