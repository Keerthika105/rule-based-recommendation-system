import json
from _common import read_lines

likes = {}
for line in read_lines():
    parts = line.split()
    if parts[1] == "LIKE":
        likes[parts[2]] = likes.get(parts[2], 0) + 1
ranked = sorted(likes.items(), key=lambda x: (-x[1], x[0]))
print(json.dumps([item for item, _ in ranked[:3]], separators=(",", ":")))
