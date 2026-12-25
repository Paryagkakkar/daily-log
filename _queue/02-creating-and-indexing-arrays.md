# Creating & Indexing Arrays

How to create a list and read values out of it with indexes.

## Creating
```python
empty = []
nums = [4, 8, 15, 16, 23, 42]
zeros = [0] * 5             # [0, 0, 0, 0, 0]
letters = list("hello")     # ['h', 'e', 'l', 'l', 'o']
counted = list(range(1, 6)) # [1, 2, 3, 4, 5]
```

## Indexing rules
- `nums[0]` is the first element; `nums[-1]` is the last.
- The valid range is `0` to `len(nums) - 1`. Anything outside raises `IndexError`.
- You can mix types in a Python list: `[1, "two", 3.0]` — though real code rarely does.

## Example
```python
nums = [4, 8, 15, 16, 23, 42]
print(nums[0])                # 4
print(nums[-1])               # 42
print(len(nums))              # 6
print(nums[len(nums) - 1])    # 42 — same as nums[-1]
print(nums[1:3])              # [8, 15] — a slice (more in lesson 07)
```

## Try it yourself
- Build `[1, 2, ..., 10]` without typing every number.
- Print the middle element of an odd-length array using `len(nums) // 2`.
- Predict first, then run: what does `nums[len(nums)]` do?
