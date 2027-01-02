# Array fundamentals — practice drill

AI-assisted practice worksheet for revising array traversal, indexing, and edge cases. Try the exercises independently before checking the expected outputs.

## 1. Trace the indices

For `nums = [7, -2, 9, 0, 4]`, predict `nums[0]`, `nums[3]`, `nums[-1]`, and `len(nums)`. Which positive index would raise an `IndexError` in Python?

## 2. Find the largest element

Write a function `maximum(nums)` that finds the largest element using a single loop without sorting or calling `max()`. Decide how to handle an empty list.

| Input | Expected output |
| --- | --- |
| `[3, 6, 1, 8]` | `8` |
| `[-8, -3, -10]` | `-3` |
| `[5]` | `5` |

Target complexity: O(n) time and O(1) auxiliary space. Hint: initialize the candidate to the first element, not zero.

## 3. Reverse in place

Reverse an array without allocating a second array. Use two indices that move toward each other.

| Input | Expected output |
| --- | --- |
| `[1, 2, 3, 4]` | `[4, 3, 2, 1]` |
| `[1, 2, 3]` | `[3, 2, 1]` |
| `[]` | `[]` |

Target complexity: O(n) time and O(1) auxiliary space.

## 4. Interview check

Explain why reading a known index is O(1), finding an arbitrary value in an unsorted array is O(n), and inserting at the front of a Python list is O(n). Identify which operations require shifting elements.

## Self-review

Implement the exercises in C++ or Python. Test negative values, duplicate values, an empty input, and a single-element input. Record your own solutions in `practice.md` when finished.

## 2026-12-30 — Evening: First adjacent drop

AI-assisted practice exercise: Given an integer array `a`, return the smallest index `i >= 1` such that `a[i] < a[i - 1]`, or `-1` if no such index exists. Use zero-based indexing; equal adjacent values are not a drop.

| Input | Expected output |
| --- | --- |
| `[2, 2, 5, 3]` | `3` |
| `[-3, -3, 0]` | `-1` |
| `[7, 6]` | `1` |
| `[]` | `-1` |
| `[4]` | `-1` |

Hint: Start at index 1 and compare each element with its predecessor. Return immediately on the first drop. Aim for O(n) time and O(1) auxiliary space.

## 2026-12-31 — Morning: Traversal and operation counting

AI-assisted concept note: A traversal examines array elements one at a time. Several constant-time operations inside one loop still take O(n) time in total; two consecutive full traversals also take O(n), while two nested full traversals take O(n²).

**Worked example:** Find the sum and the number of even elements in one pass.

```text
sum = 0
count = 0
for x in a:
    sum = sum + x
    if x % 2 == 0:
        count = count + 1
return (sum, count)
```

For `[4, -3, 0, 7, 2]`, the sum is `10` and the even count is `3`. For `[]`, return `(0, 0)`. Zero and negative even numbers count as even.

The loop visits exactly n elements; time is O(n), and auxiliary space is O(1). Interview check: if you add a second independent loop over all n elements, does the complexity become O(2n) or O(n²)? Explain why constants are dropped in Big-O notation.

## 2026-12-31 — Evening: Second-largest distinct value

AI-assisted practice exercise: Given an integer array, find its second-largest **distinct** value using just one traversal. Return `None` (or an empty optional in C++) when fewer than two distinct values exist. Do not sort or allocate a second array.

| Input | Expected output |
| --- | --- |
| `[4, 4, 1, 3]` | `3` |
| `[-9, -2, -5]` | `-5` |
| `[6, 6]` | `None` |
| `[7]` | `None` |
| `[]` | `None` |

Hint: Maintain the largest and second-largest distinct values seen so far. When a new maximum appears, move the previous maximum into second place. Ignore duplicates of the current maximum. Use an explicit missing-value state instead of initializing both candidates to zero.

Target: O(n) time and O(1) auxiliary space. Explain why scanning once is sufficient.

## 2027-01-01 — Morning: Prefix sums for range queries

AI-assisted concept note: If an array does not change and many range-sum queries are needed, precompute a prefix array `p` of length `n + 1`. Let `p[0] = 0` and `p[i + 1] = p[i] + a[i]`. Then the sum from index `l` through index `r` (both inclusive) is `p[r + 1] - p[l]`.

```text
p = [0] * (n + 1)
for i in 0 .. n-1:
    p[i+1] = p[i] + a[i]
range_sum(l, r) = p[r+1] - p[l]
```

**Worked example:** For `a = [3, -2, 5, 1]`, `p = [0, 3, 1, 6, 7]`. Query `(1, 3)` returns `7 - 3 = 4`; query `(0, 0)` returns `3 - 0 = 3`. The empty array has `p = [0]` and no valid nonempty range queries.

Preprocessing takes O(n) time and O(n) extra space; each valid query takes O(1) time. Use a sufficiently wide integer type for large cumulative sums. Interview check: why is `p[r] - p[l]` incorrect for an inclusive range?

## 2027-01-01 — Evening: Find a balance index

AI-assisted practice exercise: Return the smallest index `i` where the sum of all elements strictly to its left equals the sum of all elements strictly to its right. Do not include `a[i]` in either sum. Return `-1` if no such index exists; an empty side has sum zero.

| Input | Expected output |
| --- | --- |
| `[1, 7, 3, 6, 5, 6]` | `3` |
| `[2, 1, -1]` | `0` |
| `[0, 0, 0]` | `0` |
| `[8]` | `0` |
| `[1, 2, 3]` | `-1` |
| `[]` | `-1` |

Hint: Calculate the total sum once. During a second traversal, maintain a running prefix sum `left`. Before adding the current element, the right-side sum is `total - left - a[i]`. Compare the two sums, then update `left` if they differ.

Target: O(n) time and O(1) auxiliary space. Explain why storing the full prefix array is unnecessary for this particular query pattern.

## 2027-01-02 — Morning: Build a frequency map

AI-assisted concept note: A hash map stores key-value pairs. To count occurrences in an array, use each distinct integer as the key and its occurrence count as the value. This avoids repeatedly scanning the array for every distinct integer.

```text
freq = empty map
for x in a:
    freq[x] = freq.get(x, 0) + 1
return freq
```

**Worked example:** For `[4, -1, 4, 0, -1, 4]`, the resulting map is `{4: 3, -1: 2, 0: 1}`. An empty array produces `{}`. Map iteration order is not part of the result. In C++, `unordered_map<int, int>` supports this pattern with `++freq[x]`; in Python, use a dictionary with `get`.

With average O(1) hash-map lookup and update, building the map takes expected O(n) time and O(k) extra space for k distinct values. Hash collisions can worsen the running time. Interview check: why does a nested counting loop potentially take O(n²) instead?

## 2027-01-02 — Evening: First non-repeating element

AI-assisted practice exercise: Given an integer array, return the index of its first element that occurs exactly once in the entire array, or `-1` if every element repeats. Use zero-based indexing and preserve the original order.

| Input | Expected output |
| --- | --- |
| `[4, -1, 4, 0, -1, 4]` | `3` |
| `[5, 1, 5, 3]` | `1` |
| `[2, 2, -3, -3]` | `-1` |
| `[-7]` | `0` |
| `[]` | `-1` |

Hint: Build a frequency map in the first traversal. Scan the original array in the second traversal and return the first index whose frequency is one. Do not rely on the iteration order of a hash map.

Target: expected O(n) time and O(k) auxiliary space for k distinct elements. Explain why inspecting only the map keys may not preserve the required original order.
