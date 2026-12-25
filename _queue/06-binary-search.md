# Binary Search

Search a sorted array by repeatedly halving the range — `O(log n)`.

## Template (find first index where condition is true)
```python
def first_true(lo, hi, ok):
    # invariant: ok is False on [.. lo), True on [hi ..]
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid          # mid could be the answer — keep it
        else:
            lo = mid + 1      # mid is too small — drop it
    return lo
```
Use `lo, hi = 0, len(nums)` with `hi` as *exclusive*, so an answer can equal `len(nums)` when nothing matches.

## Standard search
```python
def bsearch(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo < len(nums) and nums[lo] == target else -1
```

## Checklist before you write it
- Is the array sorted, or is the search space monotonic ("if position `x` works, does `x + 1` also work?")?
- Can you define a yes/no predicate `ok(x)` that is `False…False True…True`? Then binary search finds the boundary.
- Compute `mid = lo + (hi - lo) // 2` if you're worried about overflow (not an issue in Python, but a habit for C++/Java).

## Complexity
`O(log n)` time, `O(1)` space. Sorted input takes `O(n log n)` to prepare.

## Pitfalls
- `mid + 1` / `hi = mid` mix-ups cause infinite loops or off-by-ones — the invariant above prevents both.
- Rotated sorted array: decide which half is sorted, then check the target against its bounds.
- Finding the range of a value = `first_true(>= x)` and `first_true(> x)`.

## Practice
- Binary Search, Search Insert Position, First Bad Version, Search in Rotated Sorted Array, Find Minimum in Rotated Sorted Array, Koko Eating Bananas.
