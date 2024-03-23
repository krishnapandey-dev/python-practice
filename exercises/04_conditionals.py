"""Practice: Conditional statements."""

def grade(mark):
    if not 0 <= mark <= 100:
        raise ValueError("mark out of range")
    if mark >= 90:
        return "A"
    elif mark >= 60:
        return "B"
    return "C"
assert grade(90) == "A" and grade(60) == "B" and grade(59) == "C"
assert ("even" if 4 % 2 == 0 else "odd") == "even"

print("PASS: Conditional statements")
