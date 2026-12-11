from math import prod
import networkx as nx

labyrinths = [[]]
with open("input.txt", "r", encoding="utf8") as f:
    for ln in f.read().splitlines():
        if ln == "":
            labyrinths.append([])
        else:
            labyrinths[-1].append(ln)


def solve_labyrinth(labyrinth):
    print("here")
    robots = []
    shelters = []
    G = nx.Graph()
    for i, line in enumerate(labyrinth):
        for j, item in enumerate(line):
            if item == "#":
                continue
            if item == "@":
                robots.append((i, j))
            if item == "S":
                shelters.append((i, j))
            if i > 0 and labyrinth[i-1][j] != "#":
                G.add_edge((i-1, j), (i, j))
            if i < len(labyrinth)-1 and labyrinth[i+1][j] != "#":
                G.add_edge((i+1, j), (i, j))
            if j > 0 and labyrinth[i][j-1] != "#":
                G.add_edge((i, j-1), (i, j))
            if j < len(line)-1 and labyrinth[i][j+1] != "#":
                G.add_edge((i, j+1), (i, j))

    B = nx.Graph()
    for i, robot in enumerate(robots):
        distances = nx.single_source_shortest_path_length(G, robot)
        for j, shelter in enumerate(shelters):
            if shelter in distances:
                B.add_edge(f"r{i}", f"s{j}", weight=distances[shelter])
    matching = nx.min_weight_matching(B, weight="weight")
    return sum(B[u][v]["weight"] for u, v in matching)


print(prod(map(solve_labyrinth, labyrinths)))
