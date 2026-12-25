# Hash Map Basics — `dict`

A hash map stores **key → value** pairs and finds the value for a key in `O(1)` on average. In Python it's the `dict`.

## The core operations
```python
ages = {"Ali": 25, "Bea": 31}
ages["Cy"] = 22              # insert / update     — O(1) avg
ages["Ali"]                  # read → 25           — O(1) avg
ages.get("Dev")              # None — safe, no error
ages.get("Dev", 0)           # 0 — default value
"Ali" in ages                # True — key membership
ages.pop("Bea")              # remove
len(ages)                    # 2
```
`ages["Nobody"]` raises `KeyError`; `.get()` never does — prefer `.get()` while learning.

## Looping
```python
for name, age in ages.items():
    print(name, "is", age)

for name in ages:            # keys only
    print(name)
```

## What can be a key?
Anything hashable (immutable): strings, numbers, tuples. Not lists or dicts.

## The idea behind "O(1)"
The key is turned into a number (its hash), which picks the bucket the value lives in — like a post-office box found by name instead of scanning every locker.

## Counting with a dict (the pattern behind many interview questions)
```python
def count_chars(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts

print(count_chars("banana"))   # {'b': 1, 'a': 3, 'n': 2}
```

## Try it yourself
- Map 3 countries to their capitals and look one up with `.get`.
- Count how many times each number appears in `[1, 2, 2, 3, 3, 3]`.
- Find the first non-repeating character in `"aabbcd"`.
