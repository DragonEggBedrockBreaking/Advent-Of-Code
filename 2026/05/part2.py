import networkx as nx

with open("input.txt", "r", encoding="utf8") as f:
    buttons = [b[1:-1] for b in f.read().splitlines()[0].split(" ")]


def process_button(i: int, b: str) -> int:
    if b.isdigit():
        i = int(str(i) + b)
    elif b.startswith("*"):
        i *= int(b[1:])
    elif b.startswith("/"):
        i //= int(b[1:])
    elif "->" in b:
        i = int(str(i).replace(*b.split("->")))
    elif b == "oct":
        i = int(str(oct(i))[2:])
    elif b == "bksp":
        if i < 10:
            i = 0
        else:
            i = int(str(i)[:-1])
    return i


G = nx.DiGraph()
G.add_nodes_from(range(10_000))
for node in range(10_000):
    for button in buttons:
        end = process_button(node, button)
        if end in G.nodes():
            G.add_edge(node, end)


print(sum(nx.descendants(G, 0)))
