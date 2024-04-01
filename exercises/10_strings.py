"""Practice: Strings slicing and formatting."""

text = "  Python Practice  "
assert text.strip() == "Python Practice"
assert "python".upper() == "PYTHON"
assert "abcdef"[1:5:2] == "bd" and "abc"[::-1] == "cba"
assert "a,b,c".split(",") == ["a", "b", "c"]
assert "-".join(["a", "b"]) == "a-b"
assert f"{3.14159:.2f}" == "3.14"

print("PASS: Strings slicing and formatting")
