# Traversing a Linked List — Length, Search, Find

Traversal is always the same loop: `cur = head; while cur: ... cur = cur.next`. Never index — there is no `node[i]`.

## The universal loop
```python
def length(head):
    count, cur = 0, head
    while cur:
        count += 1
        cur = cur.next
    return count

def contains(head, target):
    cur = head
    while cur:
        if cur.value == target:
            return True
        cur = cur.next
    return False

def find_index(head, target):        # 0-based position, -1 if missing
    i, cur = 0, head
    while cur:
        if cur.value == target:
            return i
        i += 1
        cur = cur.next
    return -1
```

## Recursive version (same walk, different clothes)
```python
def length_rec(node):
    if node is None:                   # base case
        return 0
    return 1 + length_rec(node.next)   # 1 + the rest
```

## Gotchas
- `cur.next` on `None` crashes — the loop condition is `while cur:`.
- An empty list is `head = None`; everything above returns 0 / False / -1 for it.
- `node = head` does not copy — it's another name for the first node.

## Try it yourself
- Return the sum of all values in a linked list.
- Return the last node's value.
- Count how many nodes hold an even number.
