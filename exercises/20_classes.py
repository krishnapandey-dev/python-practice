"""Practice: Classes and instance methods."""

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def passed(self):
        return self.marks >= 40

one, two = Student("Asha", 80), Student("Ravi", 30)
assert one.passed() and not two.passed()
assert one.name == "Asha"

print("PASS: Classes and instance methods")
