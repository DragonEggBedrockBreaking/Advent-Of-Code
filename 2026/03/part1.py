with open("input.txt", "r", encoding="utf8") as f:
    grid = f.read().splitlines()
rows = len(grid)
cols = len(grid[0])
squares = 0
for i, row in enumerate(grid):
    for j, col in enumerate(row):
        for k in range(1, min(rows - i, cols - j)):
            if k == 0:
                continue
            if grid[i + k][j] == ".":
                continue
            if grid[i][j + k] == ".":
                continue
            if grid[i + k][j + k] == ".":
                continue
            squares += 1
print(squares)