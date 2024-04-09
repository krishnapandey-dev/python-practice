"""Practice: Sorting and key functions."""

words = ["pear", "fig", "apple", "kiwi"]
assert sorted(words, key=lambda word: (len(word), word)) == ["fig", "kiwi", "pear", "apple"]
students = [{"name": "Asha", "mark": 80}, {"name": "Ravi", "mark": 90}]
assert sorted(students, key=lambda s: s["mark"], reverse=True)[0]["name"] == "Ravi"
assert words == ["pear", "fig", "apple", "kiwi"]

print("PASS: Sorting and key functions")
