# Depth-First Search (DFS)

Go as deep as possible in one direction before backtracking. Uses a **stack** — or recursion, which is the same thing with nicer syntax.

## Recursive DFS
```python
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    for nxt in graph[node]:
        if nxt not in visited:
            dfs(graph, nxt, visited)
    return visited
```

## Iterative DFS (no recursion limit worries)
```python
def dfs_iter(graph, start):
    visited, stack = set(), [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        for nxt in graph[node]:
            if nxt not in visited:
                stack.append(nxt)
    return visited
```

## Counting connected components
```python
def components(graph):
    seen, count = set(), 0
    for node in graph:
        if node in seen:
            continue
        count += 1
        dfs(graph, node, seen)        # consume the whole component
    return count
```

## DFS vs BFS
| | DFS | BFS |
|---|---|---|
| Data structure | stack / recursion | queue |
| Finds | any path, components | shortest path (unweighted) |
| Memory | depth of the path | width of a level |
| Order | deep first | level by level |

Both are `O(V + E)` time. Pick BFS when "shortest / least steps" matters; DFS when you need "does a path exist / explore everything".

## Try it yourself
- Run DFS from `0` on `0: [1, 2], 1: [3], 2: [3], 3: []` — compare the order with BFS.
- Count the components of edges `[(0,1), (2,3)]`.
- Return True if a path exists from `start` to `goal`.
