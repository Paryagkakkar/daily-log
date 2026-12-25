# Binary Search

Search a **sorted** array by checking the middle element and throwing away half the range each step. `O(log n)` — a million items in about 20 checks.

## The algorithm
```python
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1          # target must be on the right
        else:
            hi = mid - 1          # target must be on the left
    return -1                     # not found
```

## Step by step
`[1, 3, 5, 7, 9, 11]`, target `7`:
`mid = 2 → nums[2] = 5 < 7` → search the right half `[7, 9, 11]` → `mid = 3` → found.

## Boundary search (first index with value >= target)
```python
def first_at_least(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] >= target:
            hi = mid          # mid could be the answer — keep it
        else:
            lo = mid + 1      # mid is too small — drop it
    return lo
```

## Requirements & pitfalls
- The array **must be sorted** (or the condition must be monotonic: False…False True…True).
- Exact search: `while lo <= hi` with `lo = mid + 1` / `hi = mid - 1`.
- Boundary search: `while lo < hi` with `hi = mid`.
- Python shortcut: `bisect.bisect_left(nums, x)`.

## Try it yourself
- Binary-search `4` in `[1, 2, 4, 8, 16]` — count the comparisons.
- Find the index where `5` should be inserted in `[1, 3, 5, 7]`.
- How many halvings until 1,000,000 becomes 1?
