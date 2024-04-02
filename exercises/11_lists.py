"""Practice: Lists and copy semantics."""

values = [1, 2, 3]
values.append(4)
values.insert(0, 0)
assert values.pop() == 4
assert values == [0, 1, 2, 3]
copy = values[:]
copy[0] = 99
assert values[0] == 0
values.remove(2)
assert values == [0, 1, 3]

print("PASS: Lists and copy semantics")
