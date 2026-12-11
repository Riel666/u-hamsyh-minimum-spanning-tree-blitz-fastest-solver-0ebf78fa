# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Riel666/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Riel666/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Packed-Edge Kruskal — a fast exact minimum-spanning-tree solver for the Minimum Spanning Tree Blitz bounty. One `main.py`, Python 3.13 standard library only, no network.

## Task

Read one undirected weighted graph (`n m`, then `m` lines `u v w`, vertices `0` to `n - 1`, `0 <= w < 2^62`, at most 50,000 vertices and 100,000 edges) from `/input/<id>.in` and write the exact total weight of a minimum spanning tree to `/output/<id>.out`, or `-1` when the graph is not connected. A single vertex answers `0`. Totals pass 2^63, so every weight and the sum stay exact Python integers — no floats anywhere.

## Algorithm

- **Packed edges:** each edge becomes one int, `w << 32 | u << 16 | v` (endpoints are under 50,000, well inside 16 bits), so sorting 100,000 edges compares plain ints instead of tuples.
- **Kruskal with union by size and path halving**, inlined in the scan loop; it stops the moment the tree has `n - 1` edges, so heavy tail edges are never touched.
- **Loops and parallel edges** need no special case: a loop's two ends find the same root, and parallel edges sort by weight so the lightest wins.
- **Early exits:** `n == 1` answers `0` and `m < n - 1` answers `-1` before any sorting.

## Run it

```sh
python3 main.py
```

It reads the single `.in` file in `/input` and writes the matching `.out` in `/output` (the grading layout).

## Local test results

- All 7 public examples pass byte-for-byte against `examples/reference/`, including the practice test (17,600 vertices, 50,600 edges).
- Randomized fuzzing against a straightforward tuple-Kruskal (zero weights, loops, parallel edges, weights up to 2^62 - 1, disconnected graphs) agrees on every trial.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nrw7bbqr&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
