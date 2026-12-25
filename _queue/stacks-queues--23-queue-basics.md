# Queue Basics — FIFO

A queue is a line: first in, first out. Enqueue = join the back, dequeue = leave from the front. It's the opposite of a stack.

## Real life
- People in a queue, printer jobs, task scheduling, BFS graph traversal (lesson 36).

## Use `collections.deque`
```python
from collections import deque

q = deque()
q.append(1)         # enqueue → [1]
q.append(2)         # enqueue → [1, 2]
q.append(3)         # enqueue → [1, 2, 3]
front = q[0]        # peek → 1
first = q.popleft() # dequeue → 1, leaving [2, 3]
len(q)              # 2
bool(q)             # True — empty check
```
`deque.popleft()` is `O(1)`. A plain list has no cheap front removal — `list.pop(0)` shifts every element (`O(n)`).

## A queue built from two stacks (classic exercise)
- `in_stack`: enqueue pushes here.
- `out_stack`: dequeue pops here.
- If `out_stack` is empty when you dequeue, pour all of `in_stack` into it (that reverses the order). Amortised `O(1)` per operation.

## Try it yourself
- Enqueue `1..5`, dequeue two, print the queue.
- Simulate a checkout line for `["Ali", "Bea", "Cy"]` — process each customer in order.
- Why is `list.pop(0)` slow? What does `deque` do differently?
