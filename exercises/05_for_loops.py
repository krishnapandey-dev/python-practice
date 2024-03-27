"""Practice: For loops and ranges."""

total = 0
for value in range(1, 11):
    total += value
assert total == 55
factorial = 1
for value in range(1, 6):
    factorial *= value
assert factorial == 120
assert list(range(5, 0, -2)) == [5, 3, 1]

print("PASS: For loops and ranges")
