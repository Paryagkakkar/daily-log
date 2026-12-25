# Fast & Slow Pointers (Floyd's Tortoise and Hare)

Two pointers moving through a linked list or sequence at different speeds. Slow moves 1 step, fast moves 2 steps. They meet when there's a cycle and tell you when fast hits the end otherwise.

## Cycle detection
```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

## Finding where the cycle starts
After `slow is fast`, reset one pointer to `head` and advance both **one step at a time** — they meet at the cycle entry.

```python
def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            break
    else:
        return None                  # no cycle
    while slow is not head:
        slow, fast = slow.next, slow.next
    return slow
```
Why: if `head → cycle` is `a` steps and the cycle has length `b`, they meet at `a + k·b`. Resetting one pointer keeps the invariant.

## Other uses
- **Middle of the list** — when fast reaches the end, slow is at the middle. (Return `slow` for the second-half start; start slow with a dummy node for the first half.)
- **Palindrome linked list** — find middle with slow/fast, reverse second half, compare.
- **Duplicate number in array** (LeetCode 287) — treat `nums[i]` as a `next` pointer; it becomes a cycle problem.
- **Happy number** — the sequence either reaches 1 or loops; cycle detection tells which.

## Complexity
`O(n)` time, `O(1)` space — that's the point versus a hash set of visited nodes.

## Pitfalls
- Always check `fast and fast.next` before doing `fast.next.next` (even-length lists hit `None`).
- A single-node self-loop is a cycle — the `while` handles it.
- Floyd's finds *a* meeting point; the reset step is required for the *start* of the cycle.

## Practice
- Linked List Cycle, Linked List Cycle II, Middle of the Linked List, Palindrome Linked List, Find the Duplicate Number, Happy Number.
