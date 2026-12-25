# Updating & Inserting Elements

Changing one value is instant. Adding to the middle shifts everything after it — that cost is the thing to remember.

## Updating
```python
nums = [10, 20, 30]
nums[1] = 99          # [10, 99, 30]  — direct overwrite, instant
```

## Adding elements
```python
nums = [10, 20, 30]
nums.append(40)        # [10, 20, 30, 40]        — end, cheap
nums.insert(1, 15)     # [10, 15, 20, 30, 40]    — middle, O(n): shifts 20, 30, 40 right
nums.extend([50, 60])  # add several at the end
```

## Why `insert` in the middle is slow
The elements sit back-to-back in memory. To open a gap at index `i`, every element to the right must move one slot over. Inserting near the front of a big list is the worst case.

## Example
```python
queue = ["Ali", "Bea", "Cy"]
queue.append("Dev")       # join at the back — fast
queue.insert(0, "Zed")    # jump the line — everyone shifts right
print(queue)              # ['Zed', 'Ali', 'Bea', 'Cy', 'Dev']
```

## Try it yourself
- Start with `[]`, append `1..5`, then insert `0` at the front and `6` at the end.
- Replace every negative number in `[3, -1, 4, -1, 5]` with `0` in one loop.
- Why is `insert(0, x)` slower than `append(x)` for a list of 100,000 items?
