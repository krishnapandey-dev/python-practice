"""Practice: Dataclasses and value objects."""

from dataclasses import dataclass

@dataclass(frozen=True, order=True)
class Point:
    x: int
    y: int

assert Point(1, 2) == Point(1, 2)
assert len({Point(1, 2), Point(1, 2)}) == 1
assert sorted([Point(2, 1), Point(1, 3)]) == [Point(1, 3), Point(2, 1)]

print("PASS: Dataclasses and value objects")
