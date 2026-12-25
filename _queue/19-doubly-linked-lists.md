# Doubly Linked Lists

Each node knows both its `next` and its `prev`. You can walk in either direction and delete a node with only a reference to it.

## The node
```python
class DNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None
```

## Picture
```
None ← [ 10 ] ⇄ [ 20 ] ⇄ [ 30 ] → None
```

## Insert at head
```python
def insert_head(head, value):
    node = DNode(value)
    node.next = head
    if head:
        head.prev = node
    return node
```

## Delete a given node (no search needed)
```python
def delete_node(node):
    if node.prev:
        node.prev.next = node.next    # the previous node skips over me
    if node.next:
        node.next.prev = node.prev    # the next node points back to my prev
    node.prev = node.next = None      # clean up
```

## Use case: LRU cache
An LRU cache keeps recently used items at one end and evicts from the other. A doubly linked list gives instant move-to-front and remove-from-back; a hash map finds the nodes.

## Singly vs doubly
| | Singly | Doubly |
|---|---|---|
| Pointers per node | 1 | 2 (more memory) |
| Walk direction | forward only | both |
| Delete node with only its reference | needs the previous node | `O(1)` |
| Typical use | stacks, simple chains | LRU caches, deques |

## Try it yourself
- Build `10 ⇄ 20 ⇄ 30` and print it forward and backward.
- Insert `25` after `20`.
- Delete `30` using its node reference.
