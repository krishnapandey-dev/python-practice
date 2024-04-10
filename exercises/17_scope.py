"""Practice: Scope closures and mutable defaults."""

def make_counter():
    value = 0
    def increment():
        nonlocal value
        value += 1
        return value
    return increment

def append_item(value, items=None):
    if items is None:
        items = []
    return items + [value]
counter = make_counter()
assert counter() == 1 and counter() == 2
assert append_item(1) == [1] and append_item(2) == [2]

print("PASS: Scope closures and mutable defaults")
