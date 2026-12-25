# 1-D DP — Bottom-Up Tables

Same DP, no recursion: fill a table from the smallest case upward. Bottom-up avoids the recursion stack and makes space optimisation easy.

## Climbing stairs — bottom-up
```python
def climb(n):
    dp = [0] * (n + 1)
    dp[0] = dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
```
Read `dp[i]` as "number of ways to reach step `i`".

## House Robber (take it or skip it)
```python
def rob(houses):
    if len(houses) == 1:
        return houses[0]
    dp = [0] * len(houses)
    dp[0], dp[1] = houses[0], max(houses[0], houses[1])
    for i in range(2, len(houses)):
        dp[i] = max(dp[i - 1], houses[i] + dp[i - 2])   # skip i, or take i
    return dp[-1]
```
`[2, 7, 9, 3, 1]` → 12 (take 2 + 9 + 1).

## Coin change — minimum coins
```python
def coin_change(coins, amount):
    INF = amount + 1
    dp = [INF] * (amount + 1)
    dp[0] = 0                              # 0 coins make 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != INF else -1
```

## The 1-D pattern
```python
dp = [base] * (n + 1)
dp[0] = base_case
for i in range(1, n + 1):
    dp[i] = best_of(previous states + cost of step i)
```
Every 1-D DP is a loop asking "what came before me?".

## Space optimisation
If `dp[i]` only uses the last two values, keep two variables instead of the whole array → `O(1)` space.

## Try it yourself
- `climb(5)` — list `dp[0..5]`.
- Rob `[2, 7, 9, 3, 1]` — which houses do you pick?
- `coin_change([1, 3, 4], 6)` — trace the table; what is the minimum?
