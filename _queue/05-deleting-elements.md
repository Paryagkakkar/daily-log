# Deleting Elements

Removing from the end is cheap; removing from the front or middle shifts elements — same reason as insertion.

## Ways to delete
```python
nums = [10, 20, 30, 20, 50]

nums.pop()          # remove & return the last → 50        cheap
nums.pop(0)         # remove & return index 0 → 10        shifts everything left
nums.remove(20)     # remove the FIRST 20 by value        search + shift
del nums[1]         # remove by index
nums.clear()        # empty the list
```

## Watch the traps
- `remove(x)` raises `ValueError` if `x` isn't in the list — check with `x in nums` first, or use a comprehension.
- Deleting while looping skips neighbours — build a new list instead.

```python
nums = [1, 2, 3, 4]
for x in nums:
    if x % 2 == 0:
        nums.remove(x)        # can skip elements — dangerous pattern

nums = [x for x in nums if x % 2 != 0]   # safe: filter into a new list
```

## Filter in place (two-pointer style)
```python
def remove_value(nums, val):
    write = 0
    for x in nums:
        if x != val:
            nums[write] = x      # keep x at the next free slot
            write += 1
    del nums[write:]         # drop the leftovers
    return write             # new length
```

## Try it yourself
- Pop every element one by one from the front until empty — print the length each time.
- Remove all duplicates from `[1, 2, 2, 3, 1]`, keeping first occurrences and order.
- Why is `pop(0)` slower than `pop()` on a million-element list?
