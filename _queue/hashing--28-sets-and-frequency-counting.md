# Sets & Frequency Counting

Two tools that cover "seen before?" and "how many times?" questions: `set` and `Counter`.

## Sets
```python
s = {1, 2, 3}
s.add(4)             # insert — O(1) avg
4 in s               # True — O(1) avg (a list would scan: O(n))
s.discard(99)        # safe remove — no error if missing
s.remove(1)          # remove — KeyError if missing

nums = [3, 1, 2, 2, 3]
set(nums)            # {1, 2, 3} — instant dedupe
len(nums) == len(set(nums))   # False — there are duplicates
```
Set algebra: `a | b` union, `a & b` intersection, `a - b` difference. No order, no duplicates, no indexing (`s[0]` fails).

## Counter — frequency map with batteries
```python
from collections import Counter

c = Counter("banana")       # Counter({'a': 3, 'n': 2, 'b': 1})
c["a"]                      # 3
c["z"]                      # 0 — missing keys give 0, no KeyError
c.most_common(1)            # [('a', 3)]
for ch, times in c.items():
    print(ch, times)
```

## The patterns
```python
def has_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

def is_anagram(a, b):
    return Counter(a) == Counter(b)
```

## Try it yourself
- Remove duplicates from `[1, 2, 2, 3, 4, 4]` while keeping order (hint: `dict.fromkeys`).
- Find the elements common to `[1, 2, 3]` and `[2, 3, 4]`.
- Find the most frequent word in `"the cat sat on the mat"`.
