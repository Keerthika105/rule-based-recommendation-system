import json
from _common import read_lines

points_map = {"VIEW": 1, "LIKE": 3}
scores = {}
for line in read_lines():
    parts = line.split()
    scores[parts[3]] = scores.get(parts[3], 0) + points_map.get(parts[1], 0)
favorite = min(scores, key=lambda c: (-scores[c], c))
print(json.dumps({"favorite_category": favorite, "score": scores[favorite]}, separators=(",", ":")))
