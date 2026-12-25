# In-Place Linked List Reversal

Reverse a singly linked list in `O(n)` time and `O(1)` space by rewiring `next` pointers as you walk.

## Iterative (interview default)
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next      # save the rest
        curr.next = prev     # flip the arrow
        prev = curr          # advance prev
        curr = nxt           # advance curr
    return prev              # new head
```

## Recursive (elegant, `O(n)` stack)
```python
def reverse_list_rec(head):
    if not head or not head.next:
        return head
    new_head = reverse_list_rec(head.next)
    head.next.next = head    # the next node points back to me
    head.next = None         # break my old forward link
    return new_head
```

## Variants built on the same loop
- **Reverse a sublist `[left, right]`** — move to `left - 1`, reverse `right - left + 1` nodes, reconnect both sides.
- **Reverse in groups of `k`** — reverse each block of `k`, attach to the previous block's tail; leftover `< k` nodes stay as-is.
- **Swap pairs** — reverse in groups of 2; this is the `k = 2` special case.

## Complexity
`O(n)` time, `O(1)` extra space iteratively (`O(n)` stack recursively).

## Pitfalls
- Always save `curr.next` **before** overwriting it.
- Return `prev`, not `head` — after the loop `head` is the old first node, now the tail.
- Empty list and single node: the iterative loop returns `None` / the node untouched, which is correct.

## Practice
- Reverse Linked List (LeetCode 206), Reverse Linked List II, Swap Nodes in Pairs, Reverse Nodes in k-Group, Reorder List, Palindrome Linked List.
