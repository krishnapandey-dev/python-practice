"""Practice: While loops and loop control."""

number, digit_sum = 1204, 0
while number:
    digit_sum += number % 10
    number //= 10
assert digit_sum == 7
odd = []
for value in range(20):
    if value == 10:
        break
    if value % 2 == 0:
        continue
    odd.append(value)
assert odd == [1, 3, 5, 7, 9]

print("PASS: While loops and loop control")
