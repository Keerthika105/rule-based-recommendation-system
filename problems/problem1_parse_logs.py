import json
from _common import read_lines

results = []
for line in read_lines():
    parts = line.split()
    results.append({"user": parts[0], "action": parts[1], "item": parts[2], "category": parts[3]})
print(json.dumps(results, separators=(",", ":")))
