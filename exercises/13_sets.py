"""Practice: Sets and set algebra."""

a, b = {1, 2, 3}, {3, 4}
assert a | b == {1, 2, 3, 4}
assert a & b == {3} and a - b == {1, 2}
assert a ^ b == {1, 2, 4}
assert set([1, 1, 2]) == {1, 2}
assert {1, 2} <= a

print("PASS: Sets and set algebra")
