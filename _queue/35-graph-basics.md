# Graph Basics

A graph is a set of **nodes** (vertices) connected by **edges**. Trees are a special graph (no cycles, one root); social networks, maps, and the internet are general graphs.

## Vocabulary
- **Undirected** — edge `A—B` works both ways (friendship).
- **Directed** — `A → B` is one-way (follows, one-way street).
- **Weighted** — edges have costs (distances, time).
- **Degree** — how many edges touch a node.
- **Connected** — every node reachable from every other.
- **Cycle** — a path that returns to where it started.

## Two ways to store a graph
```python
# adjacency list — the default choice
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1],
}

# adjacency matrix — O(V²) memory, O(1) "is there an edge?"
matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 0],
    [0, 1, 0, 0],
]

# weighted: each neighbour is (node, weight)
weighted = {0: [(1, 4), (2, 1)], 1: [(2, 2)], 2: []}
```

## Building from an edge list
```python
def build(n, edges, directed=False):
    g = [[] for _ in range(n)]
    for u, v in edges:
        g[u].append(v)
        if not directed:
            g[v].append(u)      # undirected: add the reverse edge too
    return g
```

## Complexity
Adjacency list: `O(V + E)` memory, `O(deg)` to list a node's neighbours. Matrix: `O(V²)` memory, `O(1)` edge lookup.

## Try it yourself
- Build a graph from `[(0,1), (1,2), (2,0), (2,3)]` (undirected) and print each node's neighbours.
- Which node has the highest degree?
- Why is a list better than a matrix for a road map with 1,000,000 cities?
