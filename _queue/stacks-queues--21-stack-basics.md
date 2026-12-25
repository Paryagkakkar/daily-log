# Stack Basics — LIFO

A stack is a pile where you only touch the **top**: last in, first out (LIFO). Push = put on top, pop = take it off the top.

## Real life
- Undo history, browser back button, a stack of plates, the function-call stack.

## A Python list is a stack
```python
stack = []
stack.append(10)      # push   → [10]
stack.append(20)      # push   → [10, 20]
stack.append(30)      # push   → [10, 20, 30]
top = stack[-1]       # peek → 30       (doesn't remove)
last = stack.pop()    # pop  → 30       → [10, 20]
len(stack)            # 2
not stack             # False — 'is empty?' check
```

## Why stacks are fast
They only ever touch the **end** of the list, which is `O(1)`. (`pop(0)` is slow because it shifts every element — that's not a stack.)

## What stacks are for
- Reversing something (push all, pop all)
- "Most recent unfinished thing" problems
- Matching pairs (brackets, tags)
- The hidden call stack behind every recursive function

## Try it yourself
- Push `1..5`, then pop until empty printing each value.
- Use a stack to reverse the string `"hello"`.
- Write `is_empty(stack)` and `size(stack)` helpers.
