"""Practice: Comprehensions and nested data."""

assert [n * n for n in range(6) if n % 2 == 0] == [0, 4, 16]
assert {word.lower() for word in ["Java", "JAVA", "Python"]} == {"java", "python"}
matrix = [[1, 2, 3], [4, 5, 6]]
assert [value for row in matrix for value in row] == [1, 2, 3, 4, 5, 6]
assert list(map(list, zip(*matrix))) == [[1, 4], [2, 5], [3, 6]]

print("PASS: Comprehensions and nested data")
