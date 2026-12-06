import networkx as nx

with open("input.txt", "r", encoding="utf8") as f:
    instructions = [(x.split("-")[0], x.split("-")[1].split(",")) for x in f.read().splitlines()]

G = nx.Graph()
for start, ends in instructions:
    for end in ends:
        G.add_edge(start, end)

# print(nx.center(G)) # ts too triv

while len(G.nodes()) > 1:
    G.remove_nodes_from([node for node, degree in G.degree() if degree < 4])
print(G.nodes())
