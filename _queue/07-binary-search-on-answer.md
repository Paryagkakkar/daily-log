# Binary Search on the Answer

Sometimes you're not searching an array — you're searching the **answer value**. If feasibility is monotonic ("if speed `k` works, every speed `> k` works too"), binary search the smallest feasible `k`.

## The recipe
1. Identify the range of possible answers `[low, high]`.
2. Write `feasible(k)` — a greedy/simulation check that `k` is good enough (`O(n)` typically).
3. Binary search the smallest `k` where `feasible(k)` is True.

## Code skeleton
```python
def min_feasible(low, high, feasible):
    while low < high:
        mid = (low + high) // 2
        if feasible(mid):
            high = mid
        else:
            low = mid + 1
    return low
```

## Worked example — Koko Eating Bananas
Bananas `[3,6,7,11]`, `h = 8`: find the smallest speed `k` (bananas/hour) that lets her finish within `h` hours.

```python
def min_eating_speed(piles, h):
    def hours_needed(k):
        return sum((p + k - 1) // k for p in piles)   # ceil division

    return min_feasible(1, max(piles), lambda k: hours_needed(k) <= h)
```

## How to recognise it
- Wording like "minimum capacity / speed / size / time such that…" or "maximum … such that…".
- The check is easy to verify for a guessed value, but computing the optimum directly is hard.
- The range is usually `1..max` or `min..max` of the input.

## Complexity
`O(n · log range)` — e.g. `n ≤ 10⁵` with values up to `10⁹` is ~`10⁵ × 30` operations.

## Pitfalls
- Your `feasible` must be *monotonic* — if `k` works, `k + 1` must also work.
- Ceiling division in Python: `(a + b - 1) // b` (or `-(-a // b)`).
- Decide whether the answer is the smallest True or the largest True — mirror accordingly (`hi = mid` vs `hi = mid - 1` with `lo = mid`).

## Practice
- Koko Eating Bananas, Capacity to Ship Packages Within D Days, Split Array Largest Sum, Minimum Days to Make M Bouquets, Find Minimum in Rotated Sorted Array.
