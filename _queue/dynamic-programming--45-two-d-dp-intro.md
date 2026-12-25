# 2-D DP Intro — Grids & Two Sequences

When the state needs two indexes (a grid cell, or prefixes of two strings), the DP table becomes a 2-D array.

## Unique paths on a grid
Count paths from the top-left to the bottom-right, moving only right or down.
```python
def unique_paths(rows, cols):
    dp = [[1] * cols for _ in range(rows)]   # first row/column: only one way
    for r in range(1, rows):
        for c in range(1, cols):
            dp[r][c] = dp[r - 1][c] + dp[r][c - 1]   # from above + from the left
    return dp[rows - 1][cols - 1]
```
`dp[r][c]` = "number of ways to reach cell `(r, c)`".

## Min path sum
Same shape, "best" instead of "count":
```python
def min_path_sum(grid):
    R, C = len(grid), len(grid[0])
    dp = [[0] * C for _ in range(R)]
    dp[0][0] = grid[0][0]
    for r in range(R):
        for c in range(C):
            if r == 0 and c == 0:
                continue
            up = dp[r - 1][c] if r > 0 else float("inf")
            left = dp[r][c - 1] if c > 0 else float("inf")
            dp[r][c] = grid[r][c] + min(up, left)
    return dp[R - 1][C - 1]
```
`[[1, 3, 1], [1, 5, 1], [4, 2, 1]]` → 7.

## Two sequences — Longest Common Subsequence
`dp[i][j]` = LCS of `a[:i]` and `b[:j]`:
```python
def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]
```
`lcs("abcde", "ace")` → 3.

## The recipe is the same
1. What does `dp[i][j]` mean? Say it in one sentence.
2. Where does it come from? (top + left, or diagonal + top/left)
3. Base row/column (the `+1` empty prefix, or the first row/column of ones).
4. Order: row by row, left to right.

## Try it yourself
- How many unique paths from `(0, 0)` to `(2, 2)`? Trace the table.
- Verify the min path sum example returns 7.
- Write the `dp` table for `lcs("ab", "ac")` by hand.
