# Dijkstra's Shortest Path

Shortest paths from one source when edges have **non-negative weights**. Greedy: always expand the closest unfinalised node; a min-heap gives `O((V + E) log V)`.

## Implementation
```python
import heapq

def dijkstra(graph, src):                 # graph: {u: [(v, w), ...]}
    dist = {src: 0}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue                      # stale entry, skip
        for v, w in graph[u]:
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist
```

## Path reconstruction
Keep `prev[v] = u` whenever `dist[v]` improves. At the end walk backwards from the destination: `prev[dest] → ... → src` and reverse.

## Grid variant
Replace the adjacency list with 4 neighbours and `w = grid[nr][nc]` (or constant 1). Everything else is identical — the heap holds `(cost, r, c)`.

## Why it works
At the moment a node is popped with its smallest distance, no later path can beat it — every other path goes through a node at least as far away, and weights are non-negative.

## When to use it vs BFS
- Unweighted (all weights 1) → **BFS** is simpler and faster.
- Weighted, non-negative → Dijkstra.
- Negative weights → **Bellman-Ford** (`O(V·E)`).
- All pairs / dense graphs → Floyd-Warshall (`O(n³)`).

## Complexity
`O((V + E) log V)` with a binary heap; `O(V²)` with a plain array (fine for dense graphs).

## Pitfalls
- Never push a node into the heap without an improved distance — or accept stale entries and skip them (`if d > dist[u]: continue`).
- The lazy-deletion version above is the standard Python pattern; an eager version needs a decrease-key heap.
- Stop early when the target is popped for the single-pair version.

## Practice
- Network Delay Time, Path With Minimum Effort, Cheapest Flights Within K Stops (layer/state Dijkstra), Minimum Cost to Reach Destination in Time, Swim in Rising Water.
