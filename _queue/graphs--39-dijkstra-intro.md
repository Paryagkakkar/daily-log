# Dijkstra's Algorithm — Weighted Shortest Path

BFS is for unweighted graphs. When edges have a **cost** (distance, time, money), BFS can pick a longer path because it counts edges. Dijkstra always expands the cheapest node next, using a **min-heap**. Weights must be non-negative.

## The algorithm
```python
import heapq

def dijkstra(graph, start):              # graph: {u: [(v, weight), ...]}
    dist = {start: 0}
    pq = [(0, start)]                    # (total cost so far, node)
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist[node]:
            continue                     # stale entry — skip it
        for nxt, w in graph[node]:
            nd = d + w
            if nd < dist.get(nxt, float("inf")):
                dist[nxt] = nd
                heapq.heappush(pq, (nd, nxt))
    return dist
```

## How it works
1. Start at the source with distance 0.
2. Always pop the cheapest unprocessed node.
3. Relax its edges: if `d + w` beats the recorded distance, update and push.
4. Done when the heap empties (or early-exit when the target is popped).

## Example
```
0 → 1 (cost 4), 0 → 2 (cost 1), 2 → 1 (cost 2)
```
From `0`: the direct edge gives `dist[1] = 4`, but `0 → 2 → 1` gives 3 — Dijkstra finds 3.

## When to use it
- Shortest path with non-negative weighted edges (roads, costs, network delay)
- "Minimum effort / minimum time" grid problems
- Negative edges → Bellman-Ford instead
- Unweighted → plain BFS is simpler and faster

## Complexity
`O((V + E) log V)` with a heap.

## Try it yourself
- Run Dijkstra on the example graph — record the distance to each node.
- Change `0 → 1` to cost 10. Which distances change?
- Why does a negative edge break the "pop the cheapest and trust it" idea?
