"""Practice: Logical comparison and bitwise operators."""

age, has_id = 21, True
assert age >= 18 and has_id
assert not (age < 18) and (False or has_id)
assert (5 & 3, 5 | 3, 5 ^ 3, 1 << 4) == (1, 7, 6, 16)
assert 3 in [1, 2, 3] and 4 not in [1, 2, 3]
assert None is None

print("PASS: Logical comparison and bitwise operators")
