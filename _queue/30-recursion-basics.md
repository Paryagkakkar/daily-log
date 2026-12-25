# Recursion Basics

A recursive function calls **itself** on a smaller piece of the input, with a **base case** that stops the chain. Two parts, always:

1. **Base case** — the simplest input, answered directly.
2. **Recursive step** — shrink the problem, trust the recursive call, combine.

## Example — factorial
```python
def factorial(n):
    if n <= 1:                       # base case
        return 1
    return n * factorial(n - 1)      # recursive step
```
`factorial(4)` = `4 * factorial(3)` = `4 * 3 * factorial(2)` = ... = 24.

## The mental model: trust the function
To write `factorial(n)`, believe that `factorial(n-1)` works — then `n * factorial(n-1)` obviously works. You don't need to trace the whole chain in your head.

## A stack of calls
Each call waits for the one below it:
```
factorial(4)
  factorial(3)
    factorial(2)
      factorial(1) → 1       ← base case returns first
    → 2
  → 6
→ 24
```
That's why Python's recursion limit is ~1000: very deep recursion raises `RecursionError`.

## Other recursion shapes
```python
def total(nums, i=0):                # walk with an index
    if i == len(nums):
        return 0
    return nums[i] + total(nums, i + 1)

def power(base, exp):                # shrink the exponent
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
```

## Try it yourself
- Write `sum_to(n)` = `1 + 2 + ... + n` recursively.
- Write `count_down(n)` that prints `n ... 1` then `"go!"`.
- What happens if you remove the base case from `factorial`?
