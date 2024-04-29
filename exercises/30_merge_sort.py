"""Practice: Merge sort."""

def merge_sort(values):
    if len(values) < 2:
        return values[:]
    middle = len(values) // 2
    left, right = merge_sort(values[:middle]), merge_sort(values[middle:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]

values = [5, -1, 3, 3, 0]
assert merge_sort(values) == [-1, 0, 3, 3, 5]
assert values == [5, -1, 3, 3, 0] and merge_sort([]) == []

print("PASS: Merge sort")
