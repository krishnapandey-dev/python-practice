"""Practice: Gradebook mini project."""

import json

class Gradebook:
    def __init__(self):
        self.grades = {}

    def add(self, name, mark):
        if not 0 <= mark <= 100:
            raise ValueError("mark out of range")
        self.grades.setdefault(name, []).append(mark)

    def average(self, name):
        marks = self.grades[name]
        return sum(marks) / len(marks)

    def to_json(self):
        return json.dumps(self.grades, sort_keys=True)

book = Gradebook()
book.add("Asha", 70)
book.add("Asha", 90)
assert book.average("Asha") == 80
assert json.loads(book.to_json()) == {"Asha": [70, 90]}
try:
    book.add("Asha", 101)
except ValueError:
    assert book.average("Asha") == 80
else:
    raise AssertionError("invalid mark accepted")

print("PASS: Gradebook mini project")
