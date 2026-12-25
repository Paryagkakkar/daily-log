# Choosing the Right Structure

A recap day: match the wording of a problem to the structure before writing code.

## Decision guide
| You need… | Structure | Why |
|---|---|---|
| access by position | array (`list`) | `O(1)` read |
| fast add/remove at the front | `deque` / linked list | `O(1)` at the ends |
| most recent item first | stack | LIFO |
| first come, first served | queue (`deque`) | FIFO |
| "have I seen this?" / counts | `set` / `dict` | `O(1)` average lookup |
| smallest/largest next | `heapq` | `O(log n)` ordered access |
| fixed-capacity buffer | circular queue | no shifting |

## Quick cost table
| Operation | list | deque | dict/set | heap |
|---|---|---|---|---|
| middle access | `O(1)` | `O(n)` | — (by key `O(1)`) | `O(n)` |
| end add/remove | `O(1)` | `O(1)` | — | `O(log n)` |
| front add/remove | `O(n)` | `O(1)` | — | — |
| lookup by value | `O(n)` | `O(n)` | `O(1)` avg | `O(n)` |

## Phrases → structures
- "most recent", "undo", "matching brackets" → **stack**
- "in arrival order", "process next", "level by level" → **queue**
- "duplicate?", "count frequency", "seen before" → **dict / set**
- "k largest", "cheapest next", "merge sorted" → **heap**
- "insert/delete often, index access rare" → **linked list**

## Try it yourself
Name the best structure for each task, and say why in one sentence:
1. Undo in a text editor.
2. Check if an array has duplicates.
3. Print a tree level by level.
4. Get the 5 cheapest items from a huge list.
5. Reverse a string.
6. Keep the last 100 visited pages.
