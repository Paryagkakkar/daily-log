# Reversing & Rotating an Array

Classic in-place exercises that teach the **two-pointer swap** — a trick you'll reuse in many problems.

## Reverse in place (two pointers)
```python
def reverse(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        nums[lo], nums[hi] = nums[hi], nums[lo]   # swap the ends
        lo += 1
        hi -= 1
    return nums
```
Each step fixes two positions — `O(n)` time, `O(1)` extra space. Python shortcut: `nums.reverse()` (in place) or `nums[::-1]` (new list).

## Rotate right by k steps
`[1, 2, 3, 4, 5]` rotated right by 2 → `[4, 5, 1, 2, 3]`.
```python
def rotate_right(nums, k):
    n = len(nums)
    k %= n                       # rotating n times is a no-op
    nums[:] = nums[-k:] + nums[:-k]   # simple slice version
```
In-place version: reverse the whole array, reverse the first `k`, reverse the rest.

## Are two arrays rotations of each other?
`[3, 4, 5, 1, 2]` is a rotation of `[1, 2, 3, 4, 5]` because it appears inside the doubled array `[1,2,3,4,5,1,2,3,4,5]` (try it as strings: `"34512" in "1234512345"`).

## Try it yourself
- Reverse only the first half of an array.
- Rotate `[1, 2, 3, 4]` left by 2 using slicing.
- Use the doubled-string trick to check if `"cba"` is a rotation of `"abc"`.
