import collections
with open("input.txt", "r", encoding="utf8") as f:
    instructions = f.read().splitlines()[0]
counts = collections.defaultdict(int)
for instruction in instructions:
    counts[instruction] += 1
nexts = {"r": "rvbgyo", "o": "orvbgy", "y": "yorvbg", "g": "gyorvb", "b": "bgyorv", "v": "vbgyor"}
index = 0
distance = 0
points = {c: i for i, c in enumerate("roygbv")}
for _ in range(len(instructions)):
    for char in nexts["roygbv"[index]]:
        if counts[char] > 0:
            counts[char] -= 1
            new_index = points[char]
            new_distance = (new_index - index) % 6
            distance += 6 if not new_distance else new_distance
            index = new_index
            break
print(distance)

