"""Practice: JSON and CSV serialization."""

import csv
import io
import json

record = {"name": "Asha", "marks": [70, 90]}
assert json.loads(json.dumps(record)) == record
buffer = io.StringIO()
writer = csv.DictWriter(buffer, fieldnames=["name", "mark"])
writer.writeheader()
writer.writerow({"name": "Asha, S", "mark": 80})
buffer.seek(0)
assert list(csv.DictReader(buffer)) == [{"name": "Asha, S", "mark": "80"}]

print("PASS: JSON and CSV serialization")
