# Prefix Sum

Precompute cumulative sums so any range sum `nums[l..r]` becomes `prefix[r + 1] - prefix[l]` — a single subtraction instead of a loop.

## Building it
```python
def build_prefix(nums):
    prefix = [0] * (len(nums) + 1)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
    return prefix

# sum of nums[l..r] inclusive:
# prefix[r + 1] - prefix[l]
```

## Why the extra leading zero
`prefix[i]` = sum of the first `i` elements. With the 0 at the front, an empty range `l..l-1` works out to 0 naturally and there's no special case for `l == 0`.

## Subarray sum equals K (the classic)
```python
def count_subarrays(nums, k):
    seen = {0: 1}          # prefix_sum -> how many times it occurred
    total = count = 0
    for x in nums:
        total += x
        count += seen.get(total - k, 0)   # earlier prefix that makes the difference k
        seen[total] = seen.get(total, 0) + 1
    return count
```
This works with **negative** numbers too — which is why it beats sliding window there.

## 2-D version
For repeated rectangle-sum queries, build a 2-D prefix table:
`P[i+1][j+1] = grid[i][j] + P[i][j+1] + P[i+1][j] - P[i][j]`.
Rectangle `(r1,c1)..(r2,c2)` = `P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]`.

## Complexity
Build `O(n)`, each query `O(1)`, extra space `O(n)`.

## Pitfalls
- Off-by-one: range `l..r` inclusive maps to `prefix[r + 1] - prefix[l]`.
- Numbers can be negative — that's fine for prefix sums (and the reason hash-map counting is needed for "sum = k").
- Product variants need a "zero count" alongside the prefix product.

## Practice
- Range Sum Query - Immutable, Subarray Sum Equals K, Contiguous Array, Product of Array Except Self (prefix × suffix), Range Sum Query 2D.
