# Breadth-First Search (BFS)

Explore level by level from a start node using a **queue**. The first time you reach a node is the **shortest path** in an unweighted graph — that's the magic.

## Template
```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    q = deque([start])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)      # mark when ENQUEUED, not when popped
                q.append(nxt)
    return order
```

## Shortest path (unweighted) with distances
```python
def shortest(graph, start, goal):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        if node == goal:
            return dist[node]
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                q.append(nxt)
    return -1
```

## Grid version (4-directional)
Treat each cell as a node; its neighbours are the 4 adjacent cells that are inside the grid. Same queue, but with `(r, c)` tuples instead of node ids.

## When to use BFS
- Shortest number of steps / moves / edges (unweighted)
- Level-order tree traversal
- "Minimum time until…" → **multi-source BFS**: push all starting points at once

## Complexity
`O(V + E)` time, `O(V)` space.

## Try it yourself
- Run BFS on `0: [1, 2], 1: [3], 2: [3], 3: []` from `0` — what order do you get?
- Find the shortest path from `0` to `3`.
- Why must you mark a node visited at enqueue time?
