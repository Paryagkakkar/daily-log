# Deleting Nodes

To delete a node, rewire the pointer **before** it to skip over it. Finding it is `O(n)`; the rewire itself is instant.

## Delete by value (first occurrence)
```python
def delete_value(head, value):
    dummy = Node(0, head)                # dummy head makes deleting the real head easy
    prev = dummy
    while prev.next:
        if prev.next.value == value:
            prev.next = prev.next.next   # skip over it → it's gone
            break
        prev = prev.next
    return dummy.next
```
The **dummy node** trick: `prev` always exists, so you don't need a separate "what if the head is the target?" branch.

## Delete at index
```python
def delete_at(head, i):
    dummy = Node(0, head)
    prev = dummy
    for _ in range(i):
        prev = prev.next
    if prev.next:
        prev.next = prev.next.next
    return dummy.next
```

## Remove duplicates from a sorted list
```python
def dedupe_sorted(head):
    cur = head
    while cur and cur.next:
        if cur.value == cur.next.value:
            cur.next = cur.next.next      # skip the duplicate
        else:
            cur = cur.next                # only advance when nothing was deleted
    return head
```

## Why deleting the head feels special
The caller's `head` variable has to change. Returning the new head (or using a dummy node) handles that cleanly.

## Try it yourself
- Delete the value `2` from `1 → 2 → 3 → 2 → 4`.
- Delete the only node in a one-element list. What should you return?
- Remove all nodes with even values.
