points = {}
vectors = {}
betweens = {}

with open("input.txt", "r", encoding="utf8") as f:
    instructions = f.read().splitlines()

for instruction in instructions:
    if "is at" in instruction:
        point, coord = instruction.split(" is at ")
        x, y = coord.split(",")
        points[point] = int(x), int(y)
    elif "from" in instruction:
        point1, rest = instruction.split(" is ")
        vector, point2 = rest.split(" from ")
        x, y = vector.split(",")
        vectors[point1] = (point2, (int(x), int(y)))
    elif "between" in instruction:
        point1, rest = instruction.split(" is between ")
        point2, point3 = rest.split(" and ")
        betweens[point1] = (point2, point3)


def find_point(instr: str) -> tuple[int, int]:
    if instr in points:
        return points[instr]
    if instr in vectors:
        pt, vec = vectors[instr]
        coordinate = find_point(pt)
        return coordinate[0] + vec[0], coordinate[1] + vec[1]
    if instr in betweens:
        (x0, y0), (x1, y1) = map(find_point, betweens[instr])
        return (x0 + x1) // 2, (y0 + y1) // 2
    return 0, 0


print(",".join(map(str, find_point("SHOVEL"))))
