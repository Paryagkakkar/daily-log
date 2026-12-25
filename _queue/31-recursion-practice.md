# Recursion on Arrays & Strings

Recursion shines when you can peel one element off and recurse on the rest. Today: reverse, palindrome, flatten, count.

## Reverse a string
```python
def reverse(s):
    if len(s) <= 1:                 # base case: empty or one char
        return s
    return reverse(s[1:]) + s[0]    # solve the rest, put the first char at the end
```

## Palindrome check
```python
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])   # same question, smaller string
```

## Count occurrences of a target
```python
def count(nums, target):
    if not nums:
        return 0
    return (nums[0] == target) + count(nums[1:], target)
```
(In Python, `True` adds as `1` — handy, though say it out loud in interviews.)

## Flatten a nested list
```python
def flatten(items):
    out = []
    for x in items:
        if isinstance(x, list):
            out.extend(flatten(x))    # recurse into the nested list
        else:
            out.append(x)
    return out

print(flatten([1, [2, [3, 4]], 5]))   # [1, 2, 3, 4, 5]
```

## The recursion checklist
- What is the **base case**? Does it definitely stop?
- Does each call make the input **smaller**?
- Is the recursive call answering the right **sub-problem**?

## Try it yourself
- Find the maximum in an array recursively.
- Recursively remove all occurrences of a character from a string.
- Sum all even numbers in an array recursively.
