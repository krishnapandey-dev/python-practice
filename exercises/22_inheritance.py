"""Practice: Inheritance and polymorphism."""

class Animal:
    def sound(self):
        raise NotImplementedError

class Dog(Animal):
    def sound(self):
        return "woof"

class Cat(Animal):
    def sound(self):
        return "meow"

assert [animal.sound() for animal in [Dog(), Cat()]] == ["woof", "meow"]
assert isinstance(Dog(), Animal)

print("PASS: Inheritance and polymorphism")
