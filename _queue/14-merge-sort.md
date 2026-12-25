# Divide & Conquer — Merge Sort and Quickselect

Split the problem in half, solve each half, combine the results. `T(n) = 2·T(n/2) + O(n)` → `O(n log n)`.

## Merge sort
```python
def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    return merge(left, right)

def merge(a, b):
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    out.extend(a[i:]); out.extend(b[j:])
    return out
```
Stable, `O(n log n)` always, `O(n)` extra space.

## Quickselect — kth largest in `O(n)` average
The same partition idea without fully sorting:
```python
import random
def quickselect(nums, k):                     # k-th smallest, 0-indexed
    pivot = random.choice(nums)
    low  = [x for x in nums if x < pivot]
    mid  = [x for x in nums if x == pivot]
    high = [x for x in nums if x > pivot]
    if k < len(low):
        return quickselect(low, k)
    if k < len(low) + len(mid):
        return pivot
    return quickselect(high, k - len(low) - len(mid))
```

## Counting inversions (merge sort with a side effect)
While merging, if you take from the right half because `b[j] < a[i]`, then all remaining elements of `a` (`a[i:]`) form inversions with `b[j]` — add `len(a) - i` to the count. `O(n log n)` instead of `O(n²)`.

## When to reach for divide & conquer
- "Sort, then scan" problems: count inversions, closest pair, sorting a linked list.
- Selection: kth largest / smallest (quickselect, average `O(n)`).
- Matrix / search problems that split into sub-quadrants.

## Pitfalls
- Merge sort on arrays costs `O(n)` extra; on linked lists it can be `O(1)` extra.
- Quickselect worst case is `O(n²)` — a random pivot fixes the practical case.
- Recursion depth is `log n` (fine), but slicing allocates — in interviews mention `O(n log n)` total allocation if you slice.

## Practice
- Sort an Array (912), Merge Sort implementation, Kth Largest Element in an Array, Count Inversions, Sort List (linked list).
