import json
from _common import read_lines

counts = {}
for line in read_lines():
    parts = line.split()
    if parts[1] in ("VIEW", "LIKE"):
        counts[parts[3]] = counts.get(parts[3], 0) + 1
favorite = min(counts, key=lambda c: (-counts[c], c))
print(json.dumps({"recommend_from": favorite}, separators=(",", ":")))
