# Binary Search Trees (BST)

A binary tree where for **every** node: everything in the left subtree is smaller, everything in the right subtree is bigger. That ordering makes search and insert `O(log n)` when the tree is balanced.

## Search
```python
def search(root, target):
    node = root
    while node:
        if target == node.val:
            return node
        node = node.left if target < node.val else node.right
    return None
```
Each step throws away half the tree — the same idea as binary search on a sorted array.

## Insert
```python
def insert(root, val):
    if not root:
        return TreeNode(val)          # found an empty spot
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root
```

## The killer property
An **inorder** traversal (lesson 33) of a BST visits the values in sorted order. So "is this a valid BST?" reduces to "is the inorder list strictly increasing?".

## Careful
- Ordering is per-subtree: `5`'s left child `3` can have a right child `4` — `4 < 5`, fine.
- The classic bug: comparing only parent-child. You must keep bounds from **all** ancestors and pass them down.
- Worst case: inserting sorted values makes a straight chain → `O(n)`. Self-balancing trees (AVL, red-black) fix this — later.

## Try it yourself
- Insert `[8, 3, 10, 1, 6, 14]` into an empty BST, one by one. What does inorder print?
- Find the minimum value (walk left) and maximum (walk right).
- Is `8 → left 10` a valid BST?
