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
