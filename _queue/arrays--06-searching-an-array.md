# Searching an Array

Finding a value (or its position). With no order you must check each element — **linear search**. Sorted arrays unlock something much faster (Binary Search, lesson 41).

## Linear search
```python
def linear_search(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i          # found: return the index
    return -1                 # not found
```
Best case: first element (`O(1)`). Worst case: last or missing (`O(n)`).

## Python shortcuts
```python
nums = [4, 8, 15, 16, 23, 42]
16 in nums          # True  — membership test, still O(n) for lists
nums.index(16)      # 3     — raises ValueError if absent
nums.count(20)      # 0     — how many times
```

## Searching for the "best"
```python
def find_min(nums):
    smallest = nums[0]
    for x in nums:
        if x < smallest:
            smallest = x
    return smallest

def has_pair_sum(nums, target):        # O(n²) naive — a set makes it O(n) (lesson 29)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return True
    return False
```

## Try it yourself
- Return the index of the first even number, or `-1`.
- Find the second largest value in one pass.
- Count how many elements are greater than the average.
