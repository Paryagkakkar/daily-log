# Building a Singly Linked List

Create nodes, link them, and keep track of the head.

## Manual build
```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

n1, n2, n3 = Node(10), Node(20), Node(30)
n1.next = n2
n2.next = n3
head = n1            # [10] → [20] → [30] → None
```

## Build from a Python list
```python
def build(values):
    if not values:
        return None
    head = Node(values[0])
    tail = head
    for v in values[1:]:
        tail.next = Node(v)
        tail = tail.next
    return head
```
Keep a `tail` pointer while building — walking from the head for every append would make this `O(n²)`.

## A print helper (use it in every exercise)
```python
def to_list(head):
    out, cur = [], head
    while cur:
        out.append(cur.value)
        cur = cur.next
    return out

print(to_list(build([10, 20, 30])))   # [10, 20, 30]
```

## Try it yourself
- Build `1 → 2 → 3 → 4` and print its values with `to_list`.
- Change `build` so it returns `(head, tail)`.
- Write `build` recursively — what is the base case?
