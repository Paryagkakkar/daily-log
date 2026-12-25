# DP Basics — Memoisation

Dynamic programming = recursion + remembering answers so you never solve the same subproblem twice. **Memoisation** is the top-down version: keep the recursion, add a cache.

## The problem with naive recursion
```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```
`fib(40)` takes seconds and `fib(50)` takes minutes — the same values are recomputed an exponential number of times. Those are **overlapping subproblems** — the DP signal.

## Memoised
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(50))    # instant
```
Or with a plain dict:
```python
memo = {}
def fib(n):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]
```
Each `fib(k)` is computed once: `O(n)` time and space instead of exponential.

## When is a problem DP?
1. **Overlapping subproblems** — the same smaller question gets asked again and again.
2. **Optimal substructure** — the best answer is built from the best answers of smaller parts.

## The recipe
1. **State**: what does `f(n)` mean? (e.g. "ways to climb n stairs")
2. **Recurrence**: `f(n) = f(n-1) + f(n-2)`
3. **Base cases**: `f(0) = 1`, `f(1) = 1`
4. Memoise — or convert to a loop (next lesson).

## Try it yourself
- Compute `fib(30)` with and without `lru_cache`; time both.
- Count ways to climb `n` stairs with 1 or 2 steps at a time (that's Fibonacci!).
- Write the recurrence for: ways to reach step `n` if you can jump 1, 2, or 3 steps.
