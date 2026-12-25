# Hashing — Frequency Maps & Seen Sets

A hash map gives `O(1)` average lookup/insert by key. That turns "check whether this pair/value appeared before" from a nested loop into a single pass.

## Two everyday shapes
- **Seen set** — "have I encountered `x`?" (duplicates, complement lookups).
- **Frequency map** — "how many times does `x` occur?" (anagrams, top-k, majority).

## Example — two sum in one pass
```python
def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return (seen[target - x], i)
        seen[x] = i
    return None
```

## Example — count frequencies with `Counter`
```python
from collections import Counter

freq = Counter("anagram")           # {'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1}

def is_anagram(a, b):
    return Counter(a) == Counter(b)

# top-k most frequent
def top_k(nums, k):
    return [x for x, _ in Counter(nums).most_common(k)]
```

## Example — prefix state + map (longest balanced subarray)
```python
def longest_balanced(bits):          # equal 0s and 1s
    first = {0: -1}                  # balance -> earliest index
    bal = best = 0
    for i, b in enumerate(bits):
        bal += 1 if b == 1 else -1
        if bal in first:
            best = max(best, i - first[bal])
        else:
            first[bal] = i
    return best
```

## Complexity
`O(n)` time, `O(n)` space (expected). Worst case degrades to `O(n²)` if everything collides — Python's dict resists this in practice, but say "expected `O(n)`" in interviews.

## Pitfalls
- Keys must be hashable — tuples and frozensets are fine, lists and dicts are not.
- Dicts / `Counter` preserve insertion order in Python 3.7+, which "first unique character"-style problems rely on.
- Don't reach for hashing when the input is sorted and two pointers does it in `O(1)` extra space.

## Practice
- Two Sum, Valid Anagram, Group Anagrams, Longest Consecutive Sequence, Subarray Sum Equals K, Top K Frequent Elements.
