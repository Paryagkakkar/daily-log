# Kadane's Algorithm — Maximum Subarray Sum

Find the contiguous subarray with the largest sum in `O(n)` time.

## The insight
At each index `i` you have two choices:
1. Extend the running subarray with `nums[i]`, or
2. Start a fresh subarray at `nums[i]`.

Extend while the running sum is positive; the moment it goes negative it can only drag the sum down, so drop it. That's a 1-D dynamic program: `best_ending_here[i] = max(nums[i], best_ending_here[i-1] + nums[i])`.

## Code
```python
def max_subarray(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)     # extend or restart
        best = max(best, cur)
    return best
```

## Returning the actual range
```python
def max_subarray_range(nums):
    best = cur = nums[0]
    start = end = 0
    for i in range(1, len(nums)):
        if cur + nums[i] < nums[i]:   # restarting is better
            cur = nums[i]
            start = i
        else:
            cur += nums[i]
        if cur > best:
            best, end = cur, i
    return best, start, end
```

## Complexity
`O(n)` time, `O(1)` space. (Naive is `O(n²)` or `O(n³)`.)

## Pitfalls
- Initialise to `nums[0]`, **not** 0 — an all-negative array should return its largest element, not 0.
- Empty input is undefined for this problem — guard it if your problem allows empty arrays.
- Variants: maximum product subarray needs *both* min and max running products (negatives flip signs); circular array = max(normal Kadane, total − min-subarray).

## Practice
- Maximum Subarray (LeetCode 53), Maximum Product Subarray, Maximum Sum Circular Subarray, Best Time to Buy and Sell Stock (same "running best" spirit).
