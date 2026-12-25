# Inserting Nodes

Three places: at the head (cheap), at the tail (walk to the end first), or after a given node (cheap — if you already have that node).

## Insert at head
```python
def insert_head(head, value):
    node = Node(value)
    node.next = head        # new node points to the old first node
    return node             # the new node is now the head
```

## Insert at tail
```python
def insert_tail(head, value):
    node = Node(value)
    if head is None:
        return node
    cur = head
    while cur.next:         # stop at the LAST node
        cur = cur.next
    cur.next = node
    return head
```

## Insert after a given node
```python
def insert_after(node, value):
    new = Node(value)
    new.next = node.next    # 1. save the old rest
    node.next = new         # 2. link the node to the new one
```

## Insert at index `i` (0-based)
```python
def insert_at(head, i, value):
    if i == 0:
        return insert_head(head, value)
    prev = head
    for _ in range(i - 1):       # walk to the node before the spot
        prev = prev.next
    insert_after(prev, value)
    return head
```

## The one rule
**Order matters**: set the new node's `next` **before** overwriting the pointer that leads to it — otherwise you lose the rest of the list.

## Try it yourself
- Insert `5` at the head of `1 → 2 → 3`.
- Insert `4` after the node holding `2`.
- Insert at index 2 and verify the result with `to_list`.
