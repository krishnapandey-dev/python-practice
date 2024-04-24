"""Practice: Files and context managers."""

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    file = Path(directory) / "notes.txt"
    with file.open("w", encoding="utf-8") as handle:
        handle.write("Java\nPython\n")
    assert file.read_text(encoding="utf-8").splitlines() == ["Java", "Python"]
    with file.open("a", encoding="utf-8") as handle:
        handle.write("SQL\n")
    assert len(file.read_text(encoding="utf-8").splitlines()) == 3

print("PASS: Files and context managers")
