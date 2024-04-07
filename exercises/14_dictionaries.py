"""Practice: Dictionaries and frequency tables."""

counts = {}
for character in "banana":
    counts[character] = counts.get(character, 0) + 1
assert counts == {"b": 1, "a": 3, "n": 2}
assert counts.get("z", 0) == 0
squares = {number: number ** 2 for number in range(4)}
assert squares[3] == 9
assert dict(sorted(counts.items())) == counts

print("PASS: Dictionaries and frequency tables")
