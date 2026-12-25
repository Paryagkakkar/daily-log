# Topological Sort

Order the nodes of a **directed acyclic graph (DAG)** so every edge `u → v` has `u` before `v`. "Prerequisites", "build order", "course schedule".

## Kahn's algorithm (BFS on in-degrees)
```python
from collections import deque

def topo(graph, n):
    indegree = [0] * n
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1

    q = deque([i for i in range(n) if indegree[i] == 0])   # no prerequisites
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:          # all prerequisites are done
                q.append(v)

    return order if len(order) == n else []   # shorter ⇒ cycle exists
```

## Reading the result
- Nodes with in-degree 0 have no prerequisites → start there.
- As each node is processed, its dependants' in-degree drops.
- If some nodes never reach in-degree 0, they're stuck in a cycle → no valid order.

## Example — courses
`edges = [(0,1), (0,2), (1,3), (2,3)]` means "0 before 1 and 2; 1 and 2 before 3". One valid order: `[0, 1, 2, 3]`. Multiple orders are allowed — don't compare against a fixed answer.

## When to use it
- Check "can all tasks finish?" (= no cycle)
- Find any valid ordering of dependencies
- Lexicographically smallest order: use a min-heap instead of a deque

## Try it yourself
- Topo-sort `0→1, 0→2, 1→2` — list two valid answers.
- Add `3→0` and `2→3` to create a cycle — what does `topo` return?
- Name two real-life build steps that must respect a DAG.
