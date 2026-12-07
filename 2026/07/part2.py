import z3

s = z3.Solver()
variables = {}
points = []
vectors = []
betweens = []

with open("input.txt", "r", encoding="utf8") as f:
    instructions = f.read().splitlines()


def add_variable(var):
    if f"{var}_x" not in variables:
        variables[f"{var}_x"] = z3.Real(f"{var}_x")
        variables[f"{var}_y"] = z3.Real(f"{var}_y")


for instruction in instructions:
    if "is at" in instruction:
        point, coord = instruction.split(" is at ")
        x, y = coord.split(",")
        points.append((point, int(x), int(y)))
        add_variable(point)
    elif "from" in instruction:
        point1, rest = instruction.split(" is ")
        vector, point2 = rest.split(" from ")
        x, y = vector.split(",")
        vectors.append((point1, point2, int(x), int(y)))
        add_variable(point1)
        add_variable(point2)
    elif "between" in instruction:
        point1, rest = instruction.split(" is between ")
        point2, point3 = rest.split(" and ")
        betweens.append((point1, point2, point3))
        add_variable(point1)
        add_variable(point2)
        add_variable(point3)

for point, x, y in points:
    s.add(variables[f"{point}_x"] == x)
    s.add(variables[f"{point}_y"] == y)
for point1, point2, dx, dy in vectors:
    s.add(variables[f"{point2}_x"] + dx == variables[f"{point1}_x"])
    s.add(variables[f"{point2}_y"] + dy == variables[f"{point1}_y"])
for point1, point2, point3 in betweens:
    s.add(2 * variables[f"{point1}_x"] == variables[f"{point2}_x"] + variables[f"{point3}_x"])
    s.add(2 * variables[f"{point1}_y"] == variables[f"{point2}_y"] + variables[f"{point3}_y"])

s.check()
model = s.model()
x = model.eval(variables["X_x"])
y = model.eval(variables["X_y"])
print(f"{x},{y}")
