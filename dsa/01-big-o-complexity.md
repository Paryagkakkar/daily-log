# Time & Space Complexity (Big-O)

Big-O describes how an algorithm's runtime or memory grows as the input size `n` grows. Ignore constants and lower-order terms — keep the dominant one.

## The ladder
| Notation | Meaning | Typical cause |
|---|---|---|
| `O(1)` | constant | array index, hash lookup (average) |
| `O(log n)` | halves each step | binary search, balanced BST, heap push/pop |
| `O(n)` | touch each item once | single loop, linear scan |
| `O(n log n)` | sort | sorting, divide & conquer doing linear work per level |
| `O(n²)` | all pairs | nested loops, bubble/insertion sort |
| `O(2ⁿ)` | all subsets | brute-force recursion on include/exclude choices |

## Rules of thumb
- Drop constants: `O(3n)` → `O(n)`.
- Keep the dominant term: `O(n² + n)` → `O(n²)`.
- Sequential loops add; nested loops multiply.
- Recursion cost = number of calls × work per call.
- Space counts extra memory: new arrays, hash maps, and the recursion stack (depth `d` costs `O(d)`).

## Example
```python
def has_duplicate(nums):         # O(n) time, O(n) space
    seen = set()
    for x in nums:               # n iterations, O(1) each
        if x in seen:
            return True
        seen.add(x)
    return False

def has_duplicate_sorted(nums):  # O(n log n) time, O(1) space
    nums.sort()
    return any(a == b for a, b in zip(nums, nums[1:]))
```

## Pitfalls
- Hash map ops are `O(1)` *average*, `O(n)` worst case (all keys collide).
- `list.append` is `O(1)` amortized, but a resize copies `O(n)`.
- `x in list` is `O(n)`; `x in set` is `O(1)` on average.
- Nested loops over *different* inputs are `O(n·m)`, not `O(n²)`.

## Practice
- State time and space complexity for: (a) `for i in range(n): for j in range(i): ...`, (b) slicing a list `nums[k:]` inside a loop.
