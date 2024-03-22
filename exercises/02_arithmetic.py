"""Practice: Arithmetic and assignment operators."""

a, b = 17, 5
assert (a + b, a - b, a * b) == (22, 12, 85)
assert (a // b, a % b, a / b) == (3, 2, 3.4)
assert 2 ** 5 == 32
balance = 100
balance += 25
balance -= 10
assert balance == 115

print("PASS: Arithmetic and assignment operators")
