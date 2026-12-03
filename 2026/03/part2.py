with open("input.txt", "r", encoding="utf8") as f:
    grid = f.read().splitlines()
hashes = set()
for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "#":
            hashes.add((i, j))
squares = 0

rows = len(grid)

"""
(i, j) is the point we are checking from
(p, q) is the vector
"""
def check_vector(i: int, j: int, p: int, q: int) -> bool:
    m, n = i + p, j + q
    if (m, n) not in hashes:
        return False
    m += q
    n -= p
    if (m, n) not in hashes:
        return False
    m -= p
    n -= q
    return (m, n) in hashes

for I, J in hashes:
    for k in range(1, rows):
        for l in range(k):
            if check_vector(I, J, l, k - l):
                squares += 1
            if check_vector(I, J, l, l - k):
                squares += 1
            if check_vector(I, J, k - l, -l):
                squares += 1
            if check_vector(I, J, l - k, l):
                squares += 1

print(squares // 4)
