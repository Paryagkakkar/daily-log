# Two Pointers

Use two indices moving through a **sorted** array (or a string) to avoid nested loops — usually turning `O(n²)` into `O(n)`.

## Patterns
- **Opposite ends** — one pointer at the start, one at the end; move inward. Classic for pair sums.
- **Same direction (fast/slow)** — both start at the left, one moves ahead. Classic for in-place deduplication / partitioning.
- **Two arrays** — one pointer per array for merging / intersection.

## When to reach for it
- Input is sorted (or can be sorted without breaking the problem).
- You're looking for a pair / triplet with a target sum, or a contiguous condition.
- You want to modify an array in place with `O(1)` extra space.

## Example — pair with target sum (sorted input)
```python
def pair_sum(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return (lo, hi)
        if s < target:
            lo += 1      # need a bigger sum
        else:
            hi -= 1      # need a smaller sum
    return None
```

## Example — deduplicate sorted array in place
```python
def dedupe(nums):
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1      # first `slow + 1` items are unique
```

## Complexity
`O(n)` time, `O(1)` extra space (plus `O(n log n)` if you had to sort first).

## Pitfalls
- The inward-move trick only works when the array is sorted — unsorted input needs a hash map.
- In `while lo < hi`, don't move *both* pointers on a match unless the problem says so.
- Duplicate-handling in 3Sum: skip equal values after recording a triplet to avoid repeats.

## Practice
- Two Sum II (sorted array), Valid Palindrome, 3Sum, Container With Most Water, Remove Duplicates from Sorted Array.
