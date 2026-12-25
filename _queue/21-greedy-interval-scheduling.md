# Greedy — Interval Scheduling & Exchange Arguments

A greedy algorithm makes the locally best choice at each step and never reconsiders. It's correct only when the problem has the **greedy-choice property** — you usually prove it with an exchange argument ("any optimal solution can be swapped to include my first choice without getting worse").

## Activity selection — maximum non-overlapping intervals
**Greedy rule:** always pick the interval with the earliest **end** time (not the earliest start).

```python
def max_non_overlapping(intervals):
    intervals.sort(key=lambda iv: iv[1])     # by end time
    count, last_end = 0, float("-inf")
    for start, end in intervals:
        if start >= last_end:                # doesn't overlap the last chosen
            count += 1
            last_end = end
    return count
```
Moving the choice earlier in time leaves the most room for the rest — that's the exchange argument.

## Common greedy patterns
| Problem | Sort / rule |
|---|---|
| Meeting rooms II (min rooms) | sort starts & ends; sweep and count the peak |
| Non-overlapping intervals (remove fewest) | sort by end, keep maximal set |
| Min arrows to burst balloons | sort by end, shoot at each earliest end |
| Task scheduler / refuel | pick the largest available first (max-heap) |
| Jump Game | track the farthest reachable position |

## When greedy *does* work
- You can describe the optimal choice with a local, *provably safe* rule (earliest end, smallest weight, largest ratio).
- Choices don't interact: taking one doesn't change the cost of later ones.
- The problem asks for a **maximum count** or **minimum number** of selections, not a weighted combination.

## When it doesn't
- Weighted interval scheduling needs DP (`O(n log n)`).
- 0/1 knapsack: "highest value/weight ratio first" fails — needs DP.
- If you can't state an exchange argument, test the greedy answer against brute force on small inputs before committing.

## Complexity
`O(n log n)` from the sort plus one `O(n)` pass; `O(1)` extra beyond the sort.

## Pitfalls
- Sort key matters: "earliest finish" for maximum count, "earliest start" for merging intervals, "latest start" for minimum removals.
- Equal end times: either order is fine for counting.
- A greedy that works for one ordering can fail for another — test both on small cases.

## Practice
- Non-overlapping Intervals (435), Meeting Rooms II, Minimum Number of Arrows to Burst Balloons, Jump Game, Gas Station, Task Scheduler.
