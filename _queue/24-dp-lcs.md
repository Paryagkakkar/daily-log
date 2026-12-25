# Longest Common Subsequence (LCS) — 2-D DP on Strings

`LCS(a, b)` = length of the longest subsequence (not substring) present in both strings. The 2-D table here is the template for every edit-distance / alignment problem.

## State and transition
`dp[i][j]` = LCS of `a[:i]` and `b[:j]`.
- Characters match: `dp[i][j] = dp[i-1][j-1] + 1`
- Otherwise: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`

```python
def lcs(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]
```
`"abcde"`, `"ace"` → `3` (`"ace"`). `O(m·n)` time and space; roll to 2 rows for `O(min(m, n))` space.

## Reconstructing the subsequence
Walk backwards from `dp[m][n]`: on a match, prepend the character and move diagonally to `[i-1][j-1]`; otherwise move towards the larger neighbour (`dp[i-1][j]` or `dp[i][j-1]`).

## Relatives built on the same table
| Problem | Change to the transition |
|---|---|
| Longest **common substring** | match → `dp[i-1][j-1] + 1`, else `0`; track max anywhere |
| **Edit distance** (Levenshtein) | mismatch → `1 + min(delete, insert, replace)` |
| **Shortest common supersequence** | `m + n - LCS(a, b)` |
| **Longest palindromic subsequence** | `LCS(s, reverse(s))` |
| **Delete op count to equalize** | `m + n - 2·LCS` |

## Bottom-up vs memoised
Either works; bottom-up fills row by row and is easy to space-optimise. The recursion is: `if match → 1 + f(i-1,j-1)`, `else max(f(i-1,j), f(i,j-1))` — memoise `(i, j)`.

## Pitfalls
- Subsequence ≠ substring: a subsequence can skip characters, a substring must be contiguous.
- `dp` dimensions are `(m+1) × (n+1)` — the `+1` is the empty-prefix base row/column.
- Off-by-one: compare `a[i-1]` and `b[j-1]`, then transition to `dp[i-1][j-1]`.
- Edit distance: initialise `dp[i][0] = i`, `dp[0][j] = j`.

## Practice
- Longest Common Subsequence (1143), Longest Common Substring, Edit Distance (72), Longest Palindromic Subsequence (516), Shortest Common Supersequence (1092), Delete Operation for Two Strings (583).
