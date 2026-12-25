# Tree Traversals — DFS and BFS

Visiting every node once. Four orders, two families.

## DFS — go deep first (recursion)
```python
def preorder(node, out):        # root → left → right
    if node:
        out.append(node.val)
        preorder(node.left, out)
        preorder(node.right, out)

def inorder(node, out):         # left → root → right
    if node:
        inorder(node.left, out)
        out.append(node.val)
        inorder(node.right, out)

def postorder(node, out):       # left → right → root
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.val)
```

## BFS — level by level (a queue!)
```python
from collections import deque

def level_order(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):        # everything currently on this level
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        out.append(level)
    return out
```

## When to use which
| Task | Order |
|---|---|
| print the tree as drawn | preorder |
| get the values **sorted** (on a BST) | inorder |
| delete / free a tree | postorder |
| levels / shortest path | BFS with a queue |

## Try it yourself
- On the tree from lesson 32, write all four orders by hand, then check with code.
- Return the **sum of each level** using BFS.
- Print the tree level by level, one line per level.
