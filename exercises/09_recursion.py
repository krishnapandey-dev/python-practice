"""Practice: Recursion and Euclidean algorithm."""

def factorial(n):
    if n < 0:
        raise ValueError("negative input")
    return 1 if n < 2 else n * factorial(n - 1)

def gcd(a, b):
    return abs(a) if b == 0 else gcd(b, a % b)
assert factorial(0) == 1 and factorial(6) == 720
assert gcd(48, 18) == 6 and gcd(0, 7) == 7

print("PASS: Recursion and Euclidean algorithm")
