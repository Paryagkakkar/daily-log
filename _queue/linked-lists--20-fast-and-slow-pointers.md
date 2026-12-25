# Fast & Slow Pointers

Two pointers walk the list at different speeds — slow takes 1 step, fast takes 2. When fast reaches the end, slow is at the middle; if they ever meet, there's a cycle.

## Middle of the list
```python
def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next          # +1
        fast = fast.next.next     # +2
    return slow                   # second middle for even-length lists
```

## Cycle detection (Floyd's tortoise & hare)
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
Why it works: on a cycle, the gap between fast and slow shrinks by 1 each round until they land on the same node.

## Where does the cycle start?
After they meet, move one pointer back to the head and step both **one at a time** — they meet again at the cycle's entrance.
```python
def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            break
    else:
        return None
    while slow is not head:
        slow, fast = slow.next, slow.next
    return slow
```

## Why not a list/set of visited nodes?
That costs `O(n)` extra space. Two pointers uses `O(1)` — that's the whole point.

## Try it yourself
- Find the middle of `1 → 2 → 3 → 4 → 5`.
- Detect a cycle where the last node points back to the second node.
- Check whether a linked list is a palindrome using middle + reverse.
