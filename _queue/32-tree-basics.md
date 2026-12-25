# What is a Tree?

A tree is a hierarchy: one **root** node, each node points to **children** (at most 2 in a binary tree), and there are no cycles.

## Vocabulary
```
        1          ← root
       / \
      2   3        ← children of 1
     / \   \
    4   5   6      ← leaves: 4, 5, 6 (no children)
```
- **Leaf** — a node with no children.
- **Depth** of a node — edges from the root. Depth of `4` is 2.
- **Height** of the tree — longest root-to-leaf path (here 2).
- **Subtree** — any node together with all its descendants.

## The node
```python
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)
```

## A tree is a recursive idea
Every child is a *smaller tree*. That's why almost every tree solution looks like this:
```python
def depth(node):
    if node is None:
        return 0
    return 1 + max(depth(node.left), depth(node.right))
```

## Tree vs binary tree vs BST
- **Tree** — any number of children.
- **Binary tree** — at most two children (left, right).
- **Binary search tree** — binary tree with ordering: left < node < right (lesson 34).

## Try it yourself
- Count the nodes in the tree above (yes, recurse).
- Count the leaves.
- Explain why every node except the root has exactly one parent.
