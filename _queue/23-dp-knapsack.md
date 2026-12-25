# 0/1 Knapsack — Take It or Leave It

`n` items, each with weight `w[i]` and value `v[i]`; capacity `W`. Each item is taken at most once. DP over (item index, remaining capacity).

## State and transition
`dp[i][c]` = max value using the first `i` items with capacity `c`.
- Leave item `i`: `dp[i - 1][c]`
- Take item `i` (if `w[i] <= c`): `dp[i - 1][c - w[i]] + v[i]`

```python
def knapsack(weights, values, W):
    n = len(weights)
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(W + 1):
            dp[i][c] = dp[i - 1][c]                             # leave
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)  # take
    return dp[n][W]
```

## 1-D rolling array (`O(W)` space)
Iterate capacity **downwards** so `dp[c - w]` is still from the previous item — that's what enforces "each item once".
```python
def knapsack_1d(weights, values, W):
    dp = [0] * (W + 1)
    for w, v in zip(weights, values):
        for c in range(W, w - 1, -1):       # ← descending
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[W]
```

## Unbounded knapsack (items reusable)
Same 1-D loop but **ascending** `for c in range(w, W + 1)` — `dp[c - w]` may already include the current item. That's essentially the coin-change DP.

## Variations by swapping what's in the table
- **Subset sum** — `dp[s]` = can sum `s` be formed? Boolean version.
- **Partition equal subset sum** — subset sum to `total // 2`.
- **Target sum** — signs `±` map to subset sums.
- **Count partitions** — `dp[c] += dp[c - w]`, items outer for combinations.

## Complexity
`O(n · W)` time, `O(W)` space with the rolling array. `W` must be reasonably small — with huge weights, use meet-in-the-middle instead.

## Pitfalls
- 1-D loop direction is the whole ballgame: descending = 0/1 (each item once), ascending = unbounded.
- For max-value problems initialise `dp` to 0 ("capacity at most c"), not `-inf`.
- Counting problems need `dp[0] = 1` as base; max-value problems start at 0.
- Loop order in counting problems: items outer → combinations; capacity outer → permutations.

## Practice
- 0/1 Knapsack (GFG), Partition Equal Subset Sum, Subset Sum, Target Sum, Coin Change II, Ones and Zeroes.
