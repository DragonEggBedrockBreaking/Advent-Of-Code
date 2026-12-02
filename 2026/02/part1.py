with open("input.txt", "r", encoding="utf8") as f:
    instructions = f.read().splitlines()[0]
distance = 0
index = 0
points = {c: i for i, c in enumerate("roygbv")}
for instruction in instructions:
    new_index = points[instruction]
    new_distance = (new_index - index) % 6
    distance += 6 if not new_distance else new_distance
    index = new_index
print(distance)