# Recursion & Backtracking

Try a choice, recurse, then **undo** the choice. Usually: include / exclude, pick one of a set, or place something on a board and remove it. The recursive tree has one node per partial solution.

## Template
```python
def backtrack(state, choices, out):
    if goal_reached(state):          # base case: record a solution
        out.append(state.copy())
        return
    for choice in choices:
        if not valid(state, choice):
            continue
        make(state, choice)             # choose
        backtrack(state, choices, out)  # explore
        undo(state, choice)             # un-choose
```

## Example — all subsets
```python
def subsets(nums):
    out, path = [], []
    def go(i):
        out.append(path[:])              # every node is a subset
        for j in range(i, len(nums)):
            path.append(nums[j])
            go(j + 1)
            path.pop()                   # undo
    go(0)
    return out
```

## Example — permutations
```python
def permute(nums):
    out, used = [], [False] * len(nums)
    def go(path):
        if len(path) == len(nums):
            out.append(path[:]); return
        for i, x in enumerate(nums):
            if used[i]:
                continue
            used[i] = True; path.append(x)
            go(path)
            path.pop(); used[i] = False
    go([])
    return out
```

## Pruning (what makes it fast)
- Sort input + skip duplicates (`if i > start and nums[i] == nums[i-1]: continue`).
- Stop early when the current sum exceeds the target (combination sum with positive numbers).
- Board problems: mark cell before recursing, unmark after.

## Complexity
`O(n · 2ⁿ)` for subsets, `O(n · n!)` for permutations — the output itself is that big. Recursion depth `O(n)`, plus `O(n)` per path copy.

## Pitfalls
- Copy the path (`path[:]`) when recording — appending the same list mutates previous results.
- Always undo state before moving to the next sibling branch.
- Duplicate inputs: sort first, then skip equal siblings — otherwise you emit duplicates.

## Practice
- Subsets, Subsets II, Permutations, Combination Sum, Letter Combinations of a Phone Number, N-Queens, Word Search.
