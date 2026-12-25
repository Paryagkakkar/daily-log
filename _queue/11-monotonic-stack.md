# Monotonic Stack

Keep a stack whose values are always sorted (increasing or decreasing). Each new element pops everything that breaks the order — so every index is pushed and popped at most once: `O(n)`.

## Next greater element (to the right)
```python
def next_greater(nums):
    res = [-1] * len(nums)
    stack = []                       # indices with decreasing values
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            j = stack.pop()
            res[j] = x               # x is the first greater to the right
        stack.append(i)
    return res
```

## Daily temperatures (next greater, distance)
```python
def daily_temperatures(temps):
    res = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            res[j] = i - j
        stack.append(i)
    return res
```

## Largest rectangle in histogram (increasing stack)
```python
def largest_rectangle(heights):
    heights = heights + [0]          # sentinel flushes the stack
    stack, best = [], 0
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1 if stack else i
            best = max(best, height * width)
        stack.append(i)
    return best
```

## When to reach for it
- "Next / previous greater or smaller element", "how many days until…", "trapping rain water".
- Histogram-style span problems — for each bar, find how far left/right it can extend.

## How to choose direction
- **Decreasing stack** → answers "next greater" queries (pop smaller values).
- **Increasing stack** → answers "previous smaller" / span queries (pop larger values).

## Complexity
`O(n)` time (each index pushed once, popped once), `O(n)` space.

## Pitfalls
- Store indices, not values, when you need distances or spans.
- Strict vs non-strict comparison matters for duplicates (`<=` vs `<` in histogram with equal heights).
- Add a sentinel (`0` or `±inf`) to flush remaining stack entries without extra code.

## Practice
- Next Greater Element I/II, Daily Temperatures, Largest Rectangle in Histogram, Trapping Rain Water, Maximal Rectangle.
