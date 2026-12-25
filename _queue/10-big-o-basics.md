# Big-O Basics — Measuring Efficiency

Big-O tells you how the work grows when the input gets bigger. It's the vocabulary for "will this survive a million elements?".

## The common ones, fastest to slowest
`O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)`

| Growth | Name | You'll meet it in |
|---|---|---|
| `O(1)` | constant | `nums[i]`, `append`, `pop()` |
| `O(log n)` | logarithmic | binary search, heap push |
| `O(n)` | linear | one loop, `insert(i)` / `pop(i)`, `x in list` |
| `O(n log n)` | linearithmic | sorting |
| `O(n²)` | quadratic | nested loops, bubble sort |
| `O(2ⁿ)` | exponential | trying all subsets |

## Array cost cheat-sheet
| Operation | Cost |
|---|---|
| read/update `nums[i]` | `O(1)` |
| `append` / `pop()` at the end | `O(1)` |
| `insert` / `pop` at the front or middle | `O(n)` |
| search unsorted (`in`) | `O(n)` |

## Reading code
```python
for x in nums:            # O(n)
    print(x)

for x in nums:            # O(n²) — nested loop over the same input
    for y in nums:
        ...

for i in range(n):        # O(n²) — half the iterations, still quadratic
    for j in range(i):
        ...
```
Rules: drop constants (`O(2n)` → `O(n)`), keep the biggest term (`O(n² + n)` → `O(n²)`); sequential loops add, nested loops multiply.

## Try it yourself
- State the cost of: summing a list; checking membership in a list; membership in a set.
- Why is `"x" in some_string` `O(n)`? What about a dict lookup?
- For `n = 1000`, roughly how many steps are `O(n)`, `O(log n)`, `O(n²)`?
