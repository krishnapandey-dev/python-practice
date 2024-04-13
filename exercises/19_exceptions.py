"""Practice: Exceptions and validation."""

def parse_age(text):
    try:
        value = int(text)
    except ValueError as error:
        raise ValueError("age must be an integer") from error
    if value < 0:
        raise ValueError("age must be nonnegative")
    return value
assert parse_age("21") == 21
for invalid in ["abc", "-1"]:
    try:
        parse_age(invalid)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid input was accepted")

print("PASS: Exceptions and validation")
