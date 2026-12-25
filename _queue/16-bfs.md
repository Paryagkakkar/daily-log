# Breadth-First Search (BFS)

Explore a graph level by level, starting from a source. Because it visits nodes in order of distance, the **first time** you reach a node in an unweighted graph is the shortest path.

## Grid BFS (most common interview form)
```python
from collections import deque

def shortest_path(grid, start, goal):          # 0 = walkable, 1 = wall
    R, C = len(grid), len(grid[0])
    q = deque([(start[0], start[1], 0)])       # r, c, distance
    seen = {start}
    while q:
        r, c, d = q.popleft()
        if (r, c) == goal:
            return d
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in seen and grid[nr][nc] == 0:
                seen.add((nr, nc))
                q.append((nr, nc, d + 1))
    return -1
```

## General graph BFS
```python
def bfs(graph, src):
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist
```

## When to use BFS
- Shortest path in an **unweighted** graph / grid (each edge costs 1).
- Minimum number of steps / moves / turns, level-order tree traversal, "word ladder", "rotting oranges" (multi-source).
- **Multi-source BFS**: push *all* starting cells into the queue at distance 0 at once.

## Complexity
`O(V + E)` time, `O(V)` space. Grid of `R×C` is `O(R·C)`.

## Pitfalls
- Mark a node seen when you **enqueue** it, not when you dequeue it — otherwise duplicates explode the queue.
- 4-directional vs 8-directional: write the neighbour list carefully.
- Step count is usually stored alongside the node (tuple `(node, d)`) or as a level counter per BFS layer.
- BFS ≠ shortest path when edges have different weights (use Dijkstra for that).

## Practice
- Number of Islands, Rotting Oranges, 01 Matrix, Word Ladder, Open the Lock, Shortest Bridge, Binary Tree Level Order Traversal.
