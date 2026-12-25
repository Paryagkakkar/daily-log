# Sliding Window

Maintain a "window" `[left, right]` over a contiguous part of an array or string and move it forward, reusing work instead of recomputing each window from scratch.

## Two flavours
- **Fixed-size window** — window length `k` is given. Add the new element, remove the one falling out. `O(n)` instead of `O(n·k)`.
- **Variable-size window** — grow `right` until the window breaks a condition, then shrink `left` until it's valid again. Used for "longest/shortest subarray such that…".

## Fixed-size template
```python
def max_sum_k(nums, k):
    window = sum(nums[:k])
    best = window
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]   # add new, drop old
        best = max(best, window)
    return best
```

## Variable-size template (longest subarray with sum <= limit, positive nums)
```python
def longest_at_most(nums, limit):
    left = total = best = 0
    for right, x in enumerate(nums):
        total += x
        while total > limit:          # shrink until valid
            total -= nums[left]
            left += 1
        best = max(best, right - left + 1)
    return best
```

## When to reach for it
- The answer is a contiguous subarray / substring ("longest", "shortest", "contains at most K distinct", "no repeating characters").
- You need `O(n)` where a nested-loops check over all subarrays is `O(n²)`.

## Pitfalls
- Variable window needs a **monotonic** condition: adding elements can only break validity, removing can only fix it (fine with non-negative numbers and counts; breaks with negatives — use prefix sums there).
- Update the best *after* shrinking, not before.
- For "at most K distinct" use a hash map of counts; shrink while `len(counts) > K`.

## Practice
- Maximum Average Subarray I, Longest Substring Without Repeating Characters, Minimum Size Subarray Sum, Longest Repeating Character Replacement, Permutation in String.
