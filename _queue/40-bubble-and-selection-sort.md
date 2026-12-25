# Bubble & Selection Sort — The O(n²) Basics

Slow sorts, but they teach you *how* sorting works and why the fast ones are clever. Both are `O(n²)` — never use them for real data, always understand them.

## Bubble sort
Walk the array repeatedly; swap neighbours that are out of order. After each pass the largest remaining value "bubbles" to the end.
```python
def bubble(nums):
    n = len(nums)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):          # the last i items are already sorted
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:                     # a pass with no swaps → already sorted
            break
    return nums
```
Best case `O(n)` (already sorted, with the early exit), worst/average `O(n²)`.

## Selection sort
Find the smallest item, swap it to the front; repeat on the rest.
```python
def selection(nums):
    for i in range(len(nums)):
        smallest = i
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[smallest]:
                smallest = j
        nums[i], nums[smallest] = nums[smallest], nums[i]
    return nums
```
Always `O(n²)` comparisons, `O(1)` extra space, very few swaps.

| | Bubble | Selection |
|---|---|---|
| Moves | big values to the end | small values to the front |
| Swaps | many | at most `n` |
| Stable | yes | no |
| Best case | `O(n)` with the flag | `O(n²)` |

## Try it yourself
- Trace bubble sort on `[5, 1, 4, 2]` — how many swaps on the first pass?
- Trace selection sort on `[64, 25, 12, 22]`.
- Python's `sorted(nums)` runs Timsort — `O(n log n)`. So why learn these? Interviews ask you to *reason* about them.
