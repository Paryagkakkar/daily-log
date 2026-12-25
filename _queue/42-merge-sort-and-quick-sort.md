# Merge Sort & Quick Sort — O(n log n)

The fast general-purpose sorts. Both are divide and conquer: split the problem, solve the smaller pieces, combine.

## Merge sort
Split in half until single elements, then merge sorted halves back together.
```python
def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    return merge(left, right)

def merge(a, b):
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    out.extend(a[i:]); out.extend(b[j:])
    return out
```
Always `O(n log n)`, stable, `O(n)` extra space. Cost = `log n` split levels × `O(n)` merging per level.

## Quick sort
Pick a pivot, put smaller elements left and bigger elements right, recurse on both sides. No merging step needed.
```python
def quick_sort(nums):
    if len(nums) <= 1:
        return nums
    pivot = nums[len(nums) // 2]
    left  = [x for x in nums if x < pivot]
    mid   = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)
```
Average `O(n log n)`; worst case `O(n²)` if the pivot keeps being the smallest/largest.

| | Merge sort | Quick sort |
|---|---|---|
| Worst case | `O(n log n)` | `O(n²)` |
| Space | `O(n)` | `O(log n)` average (in place) |
| Stable | yes | no |
| Used by | linked lists, stable needs | many language `sort()` implementations |

## Try it yourself
- Trace merge sort on `[8, 3, 5, 1]` — show every split and merge.
- Trace quick sort on `[4, 1, 7, 3]` with pivot `4`.
- Why is merge sort a natural fit for sorting a linked list?
