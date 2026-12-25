# Common String Operations

The handful of methods and patterns you'll use constantly.

## Cleaning & splitting
```python
s = "  Hello, World  "
s.strip()            # "Hello, World"     (also lstrip / rstrip)
s.strip().lower()    # "hello, world"
s.strip().upper()    # "HELLO, WORLD"
s.replace("l", "*")  # replaces every occurrence
"a,b,c".split(",")   # ['a', 'b', 'c']
"-".join(["a", "b"]) # 'a-b'
```

## Checking
```python
"123".isdigit()          # True
"abc".isalpha()          # True
"abc".startswith("ab")   # True
"abc".find("bc")         # 1   (-1 if not found; .index raises instead)
```

## Pattern 1 — palindrome
```python
def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]
```

## Pattern 2 — count characters
```python
from collections import Counter
Counter("banana")        # Counter({'a': 3, 'n': 2, 'b': 1})
```

## Pattern 3 — reverse the words
```python
def reverse_words(sentence):
    return " ".join(sentence.split()[::-1])
```

## Two pointers on a string (same trick as arrays)
```python
def is_palindrome_clean(s):
    lo, hi = 0, len(s) - 1
    while lo < hi:
        if s[lo] != s[hi]:
            return False
        lo += 1
        hi -= 1
    return True
```

## Try it yourself
- Capitalise the first letter of every word.
- Check if two strings are anagrams: first with `sorted(a) == sorted(b)`, then with `Counter`.
- Count how many times `"ab"` appears in a string.
