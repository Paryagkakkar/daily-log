# Topological Sort (Kahn's Algorithm)

Order the vertices of a **DAG** so every edge `u → v` has `u` before `v`. "Course prerequisites", "build order", "task scheduling" — all topological sort. If the graph has a cycle, no such order exists.

## Kahn's algorithm — BFS over in-degrees
```python
from collections import deque

def topo_order(n, edges):                 # nodes 0..n-1, edges: (u, v) = u before v
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    q = deque(i for i in range(n) if indegree[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:          # all prerequisites done
                q.append(v)

    return order if len(order) == n else []   # short ⇒ cycle exists
```

## Cycle detection for free
If `len(order) < n`, some nodes never reached in-degree 0 — they sit in, or are fed by, a cycle. That's the whole of LeetCode 207 ("Course Schedule").

## Alternative — DFS post-order
Run DFS and append a node **after** visiting all its neighbours; reverse the result. It naturally handles nested dependencies and works in a single pass.

## When to use it
- Dependency ordering: build systems, package managers, course prerequisites.
- "Can all courses be finished?" → cycle check.
- "Lexicographically smallest order" → use a min-heap instead of a `deque`.
- Longest path in a DAG → DP in topological order (`dist[v] = max(dist[v], dist[u] + w)`).

## Complexity
`O(V + E)` time, `O(V + E)` space.

## Pitfalls
- Topological sort is only defined for **directed** graphs.
- Multiple valid orders exist — don't compare against one fixed answer.
- Parallel edges `(u, v)` twice inflate `indegree[v]` by 2, and `graph[u]` has `v` twice — decrements match, so it still works; dedupe only when the problem talks about distinct prerequisites.
- Cycle via Kahn: a short `order` is the signal, not an error.

## Practice
- Course Schedule I & II, Alien Dictionary, Minimum Height Trees, Find All Possible Recipes from Given Supplies, Parallel Courses.
