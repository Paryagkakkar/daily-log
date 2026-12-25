# Traversing an Array

Traversing means visiting every element once — usually with a `for` loop. It's the backbone of almost every array problem.

## Three ways to loop
```python
nums = [4, 8, 15, 16, 23, 42]

for x in nums:                  # 1. values only
    print(x)

for i in range(len(nums)):      # 2. indexes, when you need the position
    print(i, nums[i])

for i, x in enumerate(nums):    # 3. both at once — the Pythonic way
    print(i, x)
```

## What one pass can do
```python
def total(nums):
    s = 0
    for x in nums:
        s += x
    return s

def largest(nums):
    best = nums[0]              # start with the first — NOT 0 (what if all are negative?)
    for x in nums:
        if x > best:
            best = x
    return best

print(total([3, 1, 4]), largest([3, 1, 4]))   # 8  4
```
Python's built-ins do the same in one call: `sum(nums)`, `max(nums)`, `min(nums)`.

## Empty arrays
`largest([])` crashes on `nums[0]` — guard with `if not nums: return None` when the problem allows an empty input.

## Try it yourself
- Count how many numbers in an array are even.
- Print the array in reverse without using `reversed()` or slicing.
- Find the average of an array (handle the empty case).
