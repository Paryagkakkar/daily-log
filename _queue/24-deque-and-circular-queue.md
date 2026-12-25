# Deque & Circular Queue

A **deque** (double-ended queue) lets you push and pop at both ends in `O(1)`. A **circular queue** is a fixed-size queue that wraps around.

## Deque
```python
from collections import deque

d = deque([1, 2, 3])
d.append(4)          # right end    → [1, 2, 3, 4]
d.appendleft(0)      # left end     → [0, 1, 2, 3, 4]
d.pop()              # remove right → 4
d.popleft()          # remove left  → 0
d.rotate(1)          # [1, 2, 3] → [3, 1, 2]
```
A deque is a stack *and* a queue — pick whichever end you need.

## When to use which
| Need | Use |
|---|---|
| push/pop at one end only | `list` |
| push/pop at both ends | `deque` |
| sliding window (add right, drop left) | `deque` |

## A real deque use: sliding-window maximum
```python
from collections import deque

def max_in_windows(nums, k):
    d, out = deque(), []
    for i, x in enumerate(nums):
        while d and nums[d[-1]] <= x:
            d.pop()                 # keep values decreasing
        d.append(i)
        if d[0] <= i - k:
            d.popleft()             # drop the expired index
        if i >= k - 1:
            out.append(nums[d[0]])  # front = max of this window
    return out

print(max_in_windows([1, 3, -1, -3, 5, 3], 3))   # [3, 3, 5, 5]
```

## Circular queue (fixed capacity)
Keep `head`, `size` and `capacity`; the tail is at `(head + size) % capacity`. When the tail passes the end it wraps to index 0 — the same `% capacity` trick as ring buffers in hardware.

## Try it yourself
- Use a deque to check whether a word is a palindrome (compare both ends).
- Rotate a deque by `k` without converting it to a list.
- Trace `max_in_windows([2, 1, 3], 2)` by hand → should be `[2, 3]`.
