# daily-log

A beginner-friendly DSA curriculum, published **two lessons a day** at a random time inside **10:00–13:00 IST** and **18:00–21:00 IST**, by a GitHub Actions workflow. Each lesson is small enough to finish in one sitting: idea → example → code → things to try.

## Practice folders

Lessons land inside [`dsa/`](dsa/README.md), one folder per topic. Keep your own practice files in the same topic folders — anything you add to `dsa/` (on GitHub, or in your local `dsa` folder sync) is committed and pushed automatically.

| Topic | Lessons |
|---|---|
| [Arrays](dsa/arrays/README.md) | 01–10 |
| [Strings](dsa/strings/README.md) | 11–12 |
| [Linked Lists](dsa/linked-lists/README.md) | 13–20 |
| [Stacks & Queues](dsa/stacks-queues/README.md) | 21–26 |
| [Hashing](dsa/hashing/README.md) | 27–29 |
| [Recursion](dsa/recursion/README.md) | 30–31 |
| [Trees](dsa/trees/README.md) | 32–34 |
| [Graphs](dsa/graphs/README.md) | 35–39 |
| [Sorting & Searching](dsa/sorting-searching/README.md) | 40–42 |
| [Dynamic Programming](dsa/dynamic-programming/README.md) | 43–45 |

## Stats

<!-- STATS:START -->
- **Day:** 1
- **Published:** 1
- **Upcoming:** 44
- **Started:** 2026-12-25
- **Last publish:** 2026-12-25 14:01 IST
<!-- STATS:END -->

## Lessons

<!-- INDEX:START -->
| # | Lesson | Topic | Published |
|---|--------|-------|-----------|
| 01 | [What is an Array?](dsa/arrays/01-what-is-an-array.md) | arrays | 2026-12-25 14:01 IST |
<!-- INDEX:END -->

## Adding more lessons

Drop a markdown file into `_queue/` named `<topic>--<NN>-<slug>.md` (e.g. `arrays--46-sliding-window.md`) — the numeric prefix controls order, the topic picks the `dsa/<topic>/` folder, and the `# Title` line becomes the index entry. When the queue is empty, the workflow opens an issue to remind you.
