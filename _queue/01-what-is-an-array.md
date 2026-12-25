# What is an Array?

An array is a row of boxes stored **next to each other** in memory. Each box holds one value and has a numbered position called an **index**.

## Real-life picture
Think of a row of lockers numbered from 0. Locker 0 is the first — not locker 1. That's why arrays are **zero-indexed**.

## Key facts
- Order matters: the item at index `i` stays at index `i` until you change it.
- Indexes start at `0`; the last index is `len(nums) - 1`.
- Reading `nums[i]` is instant — the computer jumps straight to the position.
- In Python an array is a `list` (it can grow and shrink).

## Example
```python
nums = [40, 25, 80, 13]
# index:  0   1   2   3

print(nums[0])     # 40  — the first item
print(nums[2])     # 80  — the third item
print(nums[-1])    # 13  — negative index counts from the end
print(len(nums))   # 4   — how many boxes
```

## Try it yourself
- Make an array of 5 of your favourite songs and print the first and the last.
- What happens if you print `nums[4]` for the array above? Why?
- Is `nums[-1]` the same as `nums[len(nums) - 1]`? Test it.
