"""Practice: Search algorithms."""

def binary_search(values, target):
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1

assert binary_search([-5, 0, 3, 7], 3) == 2
assert binary_search([-5, 0, 3, 7], 9) == -1
assert binary_search([], 1) == -1

print("PASS: Search algorithms")
