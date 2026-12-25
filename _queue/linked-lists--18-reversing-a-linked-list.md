# Reversing a Linked List

Flip every arrow so `1 → 2 → 3 → None` becomes `3 → 2 → 1 → None`. You need three pointers: `prev`, `cur`, `nxt`.

## Iterative — the classic interview answer
```python
def reverse(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next      # 1. remember where we're going
        cur.next = prev     # 2. flip the arrow
        prev = cur          # 3. move prev forward
        cur = nxt           # 4. move cur forward
    return prev             # prev is the new head
```

## Step by step
```
start:  prev=None    cur = 1 → 2 → 3
step1:  None ← 1     cur = 2 → 3       (1 now points back to None)
step2:  None ← 1 ← 2 cur = 3
step3:  None ← 1 ← 2 ← 3   cur = None  → return prev = 3 (new head)
```

## Recursive — shorter, uses `O(n)` stack space
```python
def reverse_rec(node):
    if not node or not node.next:
        return node
    new_head = reverse_rec(node.next)
    node.next.next = node      # the next node points back at me
    node.next = None           # cut my old forward link
    return new_head
```

## Palindrome check (uses reverse)
Copy the list, reverse the copy, compare values. The `O(1)`-space version finds the middle with fast/slow pointers (lesson 20), reverses the second half, and compares.

## Try it yourself
- Reverse `1 → 2 → 3 → 4` by hand, drawing the pointers for each loop iteration.
- Reverse only the first `k` nodes.
- Verify that `to_list(reverse(build([1, 2, 3])))` is `[3, 2, 1]`.
