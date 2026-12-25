# Union-Find (Disjoint Set Union)

Track which elements belong to the same group under merges. `find(x)` returns the group's representative; `union(a, b)` joins two groups. Near-`O(1)` per operation with path compression + union by size.

## Implementation
```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True
```

## Example — redundant edge / cycle detection (LeetCode 684)
```python
def find_redundant_edge(edges):
    dsu = DSU(len(edges) + 1)
    for u, v in edges:
        if not dsu.union(u, v):        # already connected → this edge closes a cycle
            return [u, v]
```

## Example — count islands (union grid cells)
For each `1`, union it with its `1` neighbours; the number of remaining components is the island count. Works well when the graph is given as an edge list.

## When to use it
- Dynamic connectivity: edges are added, "are `a` and `b` connected now?"
- Kruskal's minimum spanning tree (sort edges by weight, union, stop after `n - 1` merges).
- Cycle detection in an undirected graph, counting provinces / components.
- "Accounts merge", "smallest string with swaps", "number of islands II".

## Complexity
`O(α(n))` amortized per operation — effectively `O(1)` (`α` is the inverse Ackermann function, ≤ 4 for any practical `n`). Space `O(n)`.

## Pitfalls
- Always compare **roots** (`find(a) == find(b)`), never raw parents.
- Without union by size/rank, trees degenerate into linked lists and `find` goes `O(n)`.
- Keep a `components` counter updated in `union` for instant "how many groups" answers.
- Kruskal needs edges sorted by weight; DSU itself doesn't care about weights.

## Practice
- Number of Provinces, Redundant Connection, Accounts Merge, Most Stones Removed with Same Row or Column, Number of Islands II, Kruskal's MST.
