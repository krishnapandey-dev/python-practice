"""Practice: Nested loops and patterns."""

rows = []
for row in range(1, 4):
    cells = []
    for column in range(row):
        cells.append("*")
    rows.append("".join(cells))
assert rows == ["*", "**", "***"]
multiplication = [[r * c for c in range(1, 4)] for r in range(1, 4)]
assert multiplication[2] == [3, 6, 9]

print("PASS: Nested loops and patterns")
