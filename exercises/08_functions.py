"""Practice: Functions and default arguments."""

def rectangle_area(width, height=1):
    if width < 0 or height < 0:
        raise ValueError("negative dimension")
    return width * height

def total(*values):
    return sum(values)
assert rectangle_area(3, 4) == 12
assert rectangle_area(height=2, width=5) == 10
assert rectangle_area(7) == 7 and total(1, 2, 3) == 6 and total() == 0

print("PASS: Functions and default arguments")
