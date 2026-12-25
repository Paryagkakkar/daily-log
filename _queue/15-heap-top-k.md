# Heap / Priority Queue — Top-K and Streaming Order

A heap keeps the min (or max) at the root with `O(log n)` push/pop and `O(1)` peek. For top-K problems it's the alternative to sorting: keep a heap of size `k`.

## Pattern 1 — k largest with a size-k min-heap
Keep the `k` largest seen so far; the heap root is the smallest of them — if a new number beats it, replace.
```python
import heapq

def k_largest(nums, k):
    heap = nums[:k]
    heapq.heapify(heap)                 # O(k)
    for x in nums[k:]:
        if x > heap[0]:
            heapq.heapreplace(heap, x)  # pop min, push x — O(log k)
    return heap                         # min-heap holds the k largest
```
Total `O(n log k)`, `O(k)` space — beats `O(n log n)` sort when `k ≪ n`.

## Pattern 2 — k smallest with a size-k max-heap
Python only has a min-heap, so negate values:
```python
def k_smallest(nums, k):
    heap = [-x for x in nums[:k]]
    heapq.heapify(heap)
    for x in nums[k:]:
        if x < -heap[0]:
            heapq.heapreplace(heap, -x)
    return [-x for x in heap]
```

## Pattern 3 — merge k sorted lists
Push `(value, list_index, element_index)` for each list's head; pop the smallest, advance that list. `O(N log k)` for `N` total elements.

## Pattern 4 — running median (two heaps)
- `low` = max-heap (negatives) for the smaller half, `high` = min-heap for the larger half.
- Keep `len(low) == len(high)` or `len(low) == len(high) + 1`; median = `low[0]` or average of both roots.
- Rebalance by moving the root between heaps after each insert — `O(log n)` per number.

## Complexity
Build `O(k)`, each push/pop `O(log k)`. Sorting everything first is `O(n log n)` — worth it only if you need fully sorted output.

## Pitfalls
- "Top K frequent" needs a frequency map first, then a heap over `(count, value)` pairs (or `heapq.nlargest`).
- Don't heapify inside a loop — `heapify` once, then `heappush`/`heapreplace`.
- Equal values: heap entries are tuples, so tie-break with an index to avoid comparing non-comparable objects.
- `heapreplace` = pop then push in one step (needs a non-empty heap); use `heappush` when the heap might be smaller than `k`.

## Practice
- Kth Largest Element in an Array, Top K Frequent Elements, K Closest Points to Origin, Merge k Sorted Lists, Find Median from Data Stream, Task Scheduler.
