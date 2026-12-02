import collections
with open("input.txt", "r", encoding="utf8") as f:
    lines = map(int, f.read().splitlines())
ids = collections.defaultdict(int)
for line in lines:
    ids[line] += 1
solution = 1
for i in range(3):
    minimum = min(ids, key=ids.get)
    solution *= minimum
    del ids[minimum]
print(solution)