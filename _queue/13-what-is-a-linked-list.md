# What is a Linked List?

A chain of **nodes** where each node holds a value and a pointer to the next node. Unlike arrays, nodes sit scattered in memory and are connected by pointers.

## Array vs Linked List
| | Array (`list`) | Linked List |
|---|---|---|
| Memory | one contiguous block | scattered nodes |
| Access by index | instant, `O(1)` | walk from the head, `O(n)` |
| Insert/delete at the front | `O(n)` (shift) | `O(1)` (rewire one pointer) |
| Extra memory | values only | values + pointers |

## The node
```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
```
A list is just a reference to the **head** node: `head → [10] → [20] → [30] → None`. `None` marks the end.

## Picture
```
head
  ↓
[ 10 | • ] → [ 20 | • ] → [ 30 | None ]
```

## Key consequences
- There is no `node[2]` — you start at the head and follow `next` pointers.
- Inserting/removing at the front is instant: point the new node at the old head.
- Linked lists power stacks, queues, LRU caches, and graph adjacency lists.

## Try it yourself
- Sketch a 4-node list holding `"a" → "b" → "c" → "d"`.
- In a linked list, which is faster: reading the 3rd element or deleting the first? Why?
- What does an empty linked list look like?
