# Hash Map Patterns — Two Sum & Seen Sets

The classic patterns that turn `O(n²)` nested loops into a single `O(n)` pass.

## Pattern 1 — Two Sum
Given `[2, 7, 11, 15]` and target `9`, return the two indexes. Store "what I've seen → where":
```python
def two_sum(nums, target):
    seen = {}                 # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:      # have I already seen its complement?
            return [seen[need], i]
        seen[x] = i
    return []
```
One pass, `O(n)`. Note `seen[x] = i` comes *after* the check, so an element never pairs with itself.

## Pattern 2 — last-seen map (longest unique substring)
```python
def longest_unique_substring(s):
    last, left, best = {}, 0, 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1          # jump past the old copy
        last[ch] = right
        best = max(best, right - left + 1)
    return best
```

## Pattern 3 — prefix state in a map
When the answer is about a range `[l..r]`, store the **running state before each index** and look for its complement:
- subarray sum equals `k` → store `(running_sum → how many times seen)`
- longest equal 0s and 1s → store `(balance 0s-1s → first index)`
- longest subarray with sum divisible by `k` → store `(running_sum % k → first index)`

```python
def subarray_sum_k(nums, k):
    seen, total, count = {0: 1}, 0, 0
    for x in nums:
        total += x
        count += seen.get(total - k, 0)
        seen[total] = seen.get(total, 0) + 1
    return count
```

## When to reach for a hash map
- "two things with a relation" → hash the complement
- "seen before / count / first unique" → set or Counter
- "contiguous range with a property" → prefix state map

## Try it yourself
- Run Two Sum on `[3, 3]` with target `6` — does it return `[0, 1]`?
- First non-repeating character with one pass and a dict.
- Count subarrays of `[1, 2, 3]` with sum `3`.
