with open("input.txt", "r", encoding="utf-8") as f:
    lines = list(map(list, f.read().splitlines()))

shapes = {
    ("up", "down"): "|",
    ("left", "right"): "-",
    ("up", "left"): "J",
    ("up", "right"): "L",
    ("down", "left"): "7",
    ("down", "right"): "F"
}

weights = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

changes = -1
while changes != 0:
    changes = 0
    for i, line in enumerate(lines):
        for j, pos in enumerate(line):
            if pos != ".":
                continue
            directions = []
            required = []
            if i > 0 and lines[i-1][j] in ".|F7":
                directions.append("up")
                if lines[i-1][j] != ".":
                    required.append("up")
            if i < len(lines)-1 and lines[i+1][j] in ".|LJ":
                directions.append("down")
                if lines[i+1][j] != ".":
                    required.append("down")
            if j > 0 and line[j-1] in ".-FL":
                directions.append("left")
                if line[j-1] != ".":
                    required.append("left")
            if j < len(line)-1 and line[j+1] in ".-7J":
                directions.append("right")
                if line[j+1] != ".":
                    required.append("right")
            if len(directions) == 2 or len(required) == 2:
                changes += 1
                lines[i][j] = shapes[tuple(required if len(required) == 2 else directions)]

total = 0
for i, line in enumerate(lines):
    for j, pos in enumerate(line):
        if pos in weights:
            total += weights[pos] * (1 + i + 1000*j)
print(total)
