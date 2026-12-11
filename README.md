# minimum-spanning-tree-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/imnotripper/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/imnotripper/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Packed-key Kruskal solver for the [Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun — fastest exact solver wins, ranked by CPU time.

## How it works

- **One int per edge**: `key = w << 32 | u << 16 | v` (n ≤ 50,000 < 2¹⁶, w < 2⁶²). Sorting the edges is a single C-level Timsort over plain ints — no tuples, no key function, no Python-level comparisons. Measured ~25% faster than sorting `(w, u, v)` tuples on the practice case.
- **Inline union-find**: path halving + union by size inside the scan loop, no per-edge function calls.
- **Early exit**: the scan stops the moment n−1 edges are taken; the heavy tail of the sorted list is never touched on a connected graph.
- **Fast parse**: one `map(int, data.split())` over the whole input.
- **Exact ints**: answers pass 2⁶³ (~9.1e22 on the brief's tests), so no floats anywhere. Self-loops are dropped while packing, parallel edges are kept (cheapest wins), disconnected graphs answer `-1`, one vertex answers `0`, and `m < n−1` short-circuits to `-1`.
- **File I/O only**: reads the one file in `/input`, writes `/output/<id>.out` (stdin is closed and stdout ignored in grading).

Kruskal beats Prim/Borůvka at this shape (sparse, m ≤ 100,000): the sort runs entirely in C and the Python-level work is one pass over the cheapest edges, while a heap Prim pays a Python push/pop per relaxation and Borůvka rescans every edge per phase.

## Benchmarks (local, this VM)

| case | size | time |
|---|---|---|
| practice `p1` (official) | n=17,600, m=50,600 | ~80 ms solve, ~121 ms wall incl. startup |
| synthetic max, 62-bit weights | n=50,000, m=100,000 | ~206 ms solve |
| synthetic max, small weights | n=50,000, m=100,000 | ~156 ms solve |

All 6 public examples + the practice case match the reference outputs exactly. Hidden-test caps are 1.05–1.28 s per test.

## Run it

```sh
python3 main.py
```

The grader mounts one case at `/input/<id>.in` and reads `/output/<id>.out`. For a local run:

```sh
MAKEFUN_INPUT_DIR=./sample-in MAKEFUN_OUTPUT_DIR=./sample-out python3 main.py
python3 benchmark.py   # timing + correctness on synthetic cases
```

Python 3 standard library only, no network.
