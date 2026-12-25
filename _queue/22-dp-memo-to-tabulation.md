# Dynamic Programming — From Memoisation to Tabulation

DP = recursion + remembering answers + reusing them. Two ways to fill the same table:
- **Top-down (memoisation)** — write the natural recursion, cache results by state.
- **Bottom-up (tabulation)** — order states so dependencies are computed first, fill an array/table iteratively.

## Example — climbing stairs (1 or 2 steps at a time)
```python
from functools import lru_cache

# top-down
@lru_cache(maxsize=None)
def climb(n):
    if n <= 2:
        return n
    return climb(n - 1) + climb(n - 2)

# bottom-up — O(1) space
def climb_tab(n):
    a, b = 1, 1                   # ways(0), ways(1)
    for _ in range(n):
        a, b = b, a + b
    return a
```

## The 4-step recipe
1. **State** — what does `dp[i]` mean? (e.g. "number of ways to reach step i")
2. **Transition** — how does `dp[i]` come from smaller states? (`dp[i] = dp[i-1] + dp[i-2]`)
3. **Base cases** — `dp[0] = 1`, `dp[1] = 1`.
4. **Order / answer** — iterate `i` upwards (or memoise the recursion); answer is `dp[n]`.

## Example — coin change (minimum coins)
```python
def coin_change(coins, amount):
    INF = amount + 1
    dp = [INF] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != INF else -1
```
`O(amount · len(coins))` time, `O(amount)` space.

## Recognising DP problems
- "Count the number of ways…"
- "Minimum / maximum cost, length, or value…"
- The answer depends on overlapping subproblems; naive recursion recomputes the same state many times.
- Choices chain: take/skip, jump from `i` to `i + step`.

## Top-down vs bottom-up
| | Top-down | Bottom-up |
|---|---|---|
| You start from | natural recursion | explicit state order |
| Visits | only needed states | all states |
| Risk | recursion depth | wrong iteration order |
| Space trimming | hard | easy (keep last row / 2 variables) |

## Pitfalls
- Wrong state definition is the #1 bug — write the meaning of `dp[i]` in a comment first.
- Base case off by one (`dp[0] = 0` vs `1` depends on what `dp[i]` *means*).
- Return `-1` / `INF` handling: don't return `INF` as if it were a real answer.
- Python `lru_cache` on a method keeps `self` in the key — fine for local functions, leaky for long-lived objects.

## Practice
- Climbing Stairs, House Robber, Coin Change, Longest Increasing Subsequence, Word Break, Jump Game II.
