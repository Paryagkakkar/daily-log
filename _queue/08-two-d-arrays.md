# 2-D Arrays (Matrices)

A 2-D array is a list of lists — a grid of rows and columns. `grid[r][c]` means row `r`, column `c`.

## Creating
```python
grid = [
    [1, 2, 3],
    [4, 5, 6],
]
print(grid[1][2])       # 6 — row 1, column 2 (second row, third column)

rows, cols = 2, 3
zeros = [[0] * cols for _ in range(rows)]   # safe: each row is its own list
# bad = [[0] * cols] * rows                 # every row is the SAME list!
```

## Walking a grid
```python
for r in range(len(grid)):
    for c in range(len(grid[0])):
        print(grid[r][c], end=" ")
    print()

for row in grid:            # when you only need the values
    for val in row:
        print(val, end=" ")
```

## Neighbours (4-directional moves)
```python
def neighbours(grid, r, c):
    R, C = len(grid), len(grid[0])
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C:     # stay inside the grid
            yield nr, nc
```

## Try it yourself
- Sum all elements of a matrix; then sum only the main diagonal.
- Transpose a matrix (swap rows and columns).
- Print the four corners of any matrix that is at least 2×2.
