"""Practice: Variables and built in types."""

name, age, height, student = "KP", 20, 1.80, True
assert isinstance(name, str) and isinstance(age, int)
assert height > 1.5 and student
assert int("42") == 42 and str(42) == "42"
assert float("2.5") == 2.5

print("PASS: Variables and built in types")
