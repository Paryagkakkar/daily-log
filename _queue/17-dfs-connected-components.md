# DFS & Connected Components

Go as deep as possible before backtracking. DFS answers "which nodes are reachable from here?" and is the natural tool for painting an entire connected component.

## Grid DFS — count islands
```python
def num_islands(grid):
    if not grid or not grid[0]:
        return 0
    R, C = len(grid), len(grid[0])

    def flood(r, c):
        if r < 0 or r >= R or c < 0 or c >= C or grid[r][c] != "1":
            return
        grid[r][c] = "0"                # mark visited in place
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            flood(r + dr, c + dc)

    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == "1":
                count += 1
                flood(r, c)             # sink the whole island
    return count
```

## Graph DFS — iterative (no recursion-limit worries)
```python
def dfs(graph, src):
    seen = set()
    stack = [src]
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        for v in graph[u]:
            if v not in seen:
                stack.append(v)
    return seen
```

## Counting connected components in an undirected graph
Loop `for u in nodes: if u not in seen: count += 1; dfs(u)` — each DFS call consumes one whole component.

## When to use DFS vs BFS
- **DFS** — reachability, components, cycle detection (in directed graphs via colours), topological sort (post-order), path reconstruction, backtracking over choices.
- **BFS** — shortest path in an unweighted graph, level order.

## Complexity
`O(V + E)` time, `O(V)` space (stack / recursion depth). Grids: `O(R·C)`.

## Pitfalls
- Mark visited **before** pushing neighbours (or check on pop, as above) — otherwise a node can be pushed many times.
- Python recursion limit (~1000) — use an explicit stack or `sys.setrecursionlimit` for large graphs.
- Don't mutate input when it's shared (copy the grid, or use a `seen` set).
- Directed cycle detection needs 3 states (unvisited / in-progress / done), not just a visited set.

## Practice
- Number of Islands, Max Area of Island, Clone Graph, Number of Provinces, Course Schedule (cycle detection), Surrounded Regions, Flood Fill.
