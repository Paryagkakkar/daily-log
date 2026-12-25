# Slicing, Copying & the Reference Trap

Slicing grabs a piece of an array. Copying is where beginners get bitten: `b = a` does **not** copy a list.

## Slicing — `nums[start:stop:step]`
```python
nums = [0, 1, 2, 3, 4, 5]
nums[1:4]      # [1, 2, 3]        start included, stop excluded
nums[:3]       # [0, 1, 2]        from the beginning
nums[3:]       # [3, 4, 5]        to the end
nums[-2:]      # [4, 5]           last two
nums[::2]      # [0, 2, 4]        every second
nums[::-1]     # [5, 4, 3, 2, 1, 0]   reversed copy
```
Out-of-range bounds are clamped, not errors: `nums[2:100]` → `[2, 3, 4, 5]`.

## The copy trap
```python
a = [1, 2, 3]
b = a                  # b is the SAME list — two names, one object
b.append(4)
print(a)               # [1, 2, 3, 4] — a changed too!

c = a.copy()           # real copy
c.append(99)
print(a)               # unchanged
```
Other copies: `a[:]`, `list(a)`. For 2-D arrays use `[row[:] for row in grid]` — `grid.copy()` copies only the outer list.

## Why it happens
A list variable holds a **reference** (an arrow) to the list. `b = a` copies the arrow, not the boxes. `a.copy()` builds a new list with the same values.

## Try it yourself
- Reverse a list three ways: slice, loop, `reversed()`.
- Check if `nums` is a palindrome with `nums == nums[::-1]`.
- Rotate left by one using slicing: `nums[1:] + nums[:1]`.
