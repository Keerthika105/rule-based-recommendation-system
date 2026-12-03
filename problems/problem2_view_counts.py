import json
from _common import read_lines

view_counts = {}
for line in read_lines():
    parts = line.split()
    if parts[1] == "VIEW":
        view_counts[parts[2]] = view_counts.get(parts[2], 0) + 1
print(json.dumps(view_counts, separators=(",", ":")))
