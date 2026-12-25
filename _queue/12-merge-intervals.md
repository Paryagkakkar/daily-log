# Merge Intervals

Sort intervals by start; then any interval that overlaps the previous one gets absorbed into it. One pass after sorting.

## Code
```python
def merge(intervals):
    intervals.sort()                          # by start, then end
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:            # overlaps or touches
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```
`[[1,3],[2,6],[8,10],[15,18]] → [[1,6],[8,10],[15,18]]`.

## Insert a new interval (already sorted, non-overlapping)
```python
def insert(intervals, new):
    res, i, n = [], 0, len(intervals)
    while i < n and intervals[i][1] < new[0]:       # strictly before
        res.append(intervals[i]); i += 1
    while i < n and intervals[i][0] <= new[1]:      # overlapping
        new[0] = min(new[0], intervals[i][0])
        new[1] = max(new[1], intervals[i][1])
        i += 1
    res.append(new)
    res.extend(intervals[i:])
    return res
```

## Interval intersection (two sorted lists)
```python
def intersect(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if lo <= hi:
            out.append([lo, hi])
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return out
```

## Meeting rooms — the same ideas inverted
- **Can attend all?** Sort by start; if any start < previous end → conflict. `O(n log n)`.
- **Minimum rooms needed?** Sort starts and ends separately; sweep and count how many overlaps peak at once.

## Complexity
`O(n log n)` for the sort, `O(n)` sweep, `O(n)` extra space for output.

## Pitfalls
- Sort **by start** first — merging unsorted input is wrong.
- Closed intervals: `start <= prev_end` means touching endpoints overlap; use `<` for half-open intervals `[a, b)`.
- Don't forget to take `max(prev_end, end)` — a later interval can extend the merged range (e.g. `[1,10]` + `[2,3]`).

## Practice
- Merge Intervals (LeetCode 56), Insert Interval, Non-overlapping Intervals, Meeting Rooms I/II, Interval List Intersections.
