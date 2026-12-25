# Priority Queue & Heap Basics

A priority queue always hands you the **smallest** (or largest) item next, regardless of insertion order. Python's `heapq` implements it on top of a plain list.

## Using heapq (min-heap)
```python
import heapq

h = []
heapq.heappush(h, 5)     # O(log n)
heapq.heappush(h, 1)
heapq.heappush(h, 3)
h[0]                     # 1 — always the smallest, O(1) peek
heapq.heappop(h)         # 1 — removes and returns it, O(log n)
```

## Build from an existing list
```python
h = [5, 1, 3, 8]
heapq.heapify(h)         # O(n) — faster than pushing one by one
```

## Max-heap (negate the values)
```python
h = [-x for x in [5, 1, 3]]
heapq.heapify(h)
print(-heapq.heappop(h))   # 5 — the largest
```

## Why it matters
"Top k", "next smallest", "shortest task first", "merge k sorted lists" are heap problems. A sorted list can also give you the smallest, but removing the next one from its front costs `O(n)` — the heap does it in `O(log n)`.

## Try it yourself
- Push `[7, 2, 9, 4]` one by one and pop everything — what order comes out?
- Keep the 3 largest numbers of `[5, 1, 9, 3, 8, 2]` using a min-heap of size 3.
- Use a heap to merge three sorted lists into one sorted list.
