# Strings Are Sequences

A string is a sequence of characters, indexed just like an array — `s[0]` is the first character. The big difference: strings are **immutable**.

## Indexing & slicing (same as arrays)
```python
s = "python"
s[0]          # 'p'
s[-1]         # 'n'
s[1:4]        # 'yth'
s[::-1]       # 'nohtyp'  — reversed copy
len(s)        # 6
```

## Immutable = you can't change it in place
```python
s = "cat"
s[0] = "b"          # TypeError: strings don't support item assignment
s = "b" + s[1:]     # make a NEW string instead → "bat"
```
Building a string with `+=` inside a big loop is slow (`O(n²)`): every `+` copies the whole string. Collect pieces in a list and `"".join(parts)` at the end.

## Looping
```python
for ch in "abc":
    print(ch)

for i, ch in enumerate("abc"):
    print(i, ch)
```

## Characters are tiny strings
```python
ord("a")        # 97 — character → code number
chr(97)         # 'a' — code number → character
"a" <= "b"      # True — strings compare alphabetically
```

## Try it yourself
- Print the first and last character of `"hello"`.
- Count the vowels in a string.
- Why does `s = s + "!"` inside a 10,000-iteration loop get slow?
