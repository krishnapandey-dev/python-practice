"""Practice: Modules and standard library."""

from math import isqrt, gcd
from statistics import mean, median
from collections import Counter
assert isqrt(26) == 5 and gcd(48, 18) == 6
assert mean([1, 2, 6]) == 3 and median([3, 1, 2]) == 2
assert Counter("banana").most_common(1) == [("a", 3)]

print("PASS: Modules and standard library")
