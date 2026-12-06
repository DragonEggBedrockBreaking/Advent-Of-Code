import networkx as nx

TARGET = 2026 # 7 for sample, 2026 for real

with open("input.txt", "r", encoding="utf8") as f:
    instructions = [(x.split("-")[0], x.split("-")[1].split(",")) for x in f.read().splitlines()]

G = nx.Graph()
for start, ends in instructions:
    for end in ends:
        G.add_edge(int(start), int(end))

possibles = []
coordinates = [(47, 30), (29, 59), (56, 35)]
# coordinates = [(11,20),(10,22),(12,20)]
for i in range(1, 4):
    possibles_i = set()
    manhattan = int(nx.shortest_path_length(G, i, TARGET))
    for j in range(manhattan + 1):
        possibles_i.add((coordinates[i-1][0] + j, coordinates[i-1][1] + (manhattan - j)))
        possibles_i.add((coordinates[i-1][0] - j, coordinates[i-1][1] + (manhattan - j)))
        possibles_i.add((coordinates[i-1][0] + j, coordinates[i-1][1] - (manhattan - j)))
        possibles_i.add((coordinates[i-1][0] - j, coordinates[i-1][1] - (manhattan - j)))
    possibles.append(possibles_i)

print(set.intersection(*possibles))
