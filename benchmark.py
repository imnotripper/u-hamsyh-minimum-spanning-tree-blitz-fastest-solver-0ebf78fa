#!/usr/bin/env python3
"""Correctness + timing checks for the MST Blitz solver.

Builds synthetic graphs (max-size random, small-weight, disconnected,
parallel edges, self-loops), checks solve() against a slow textbook
Kruskal, and reports timings. Run: python3 benchmark.py
"""

import random
import time

from main import solve


def reference(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = taken = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[rv] = ru
            total += w
            taken += 1
    return total if taken == n - 1 else -1


def encode(n, edges):
    lines = [f"{n} {len(edges)}"] + [f"{u} {v} {w}" for u, v, w in edges]
    return ("\n".join(lines) + "\n").encode()


def check(name, n, edges):
    data = encode(n, edges)
    t0 = time.perf_counter()
    got = solve(data)
    dt = (time.perf_counter() - t0) * 1000
    want = reference(n, edges)
    status = "OK " if got == want else "FAIL"
    print(f"{status} {name}: n={n} m={len(edges)} {dt:.1f} ms answer={got}")
    assert got == want, (name, got, want)


def main():
    rng = random.Random(20261211)
    # max-size connected, 62-bit weights
    n, m = 50000, 100000
    edges = [(i, i + 1, rng.getrandbits(62)) for i in range(n - 1)]
    edges += [
        (rng.randrange(n), rng.randrange(n), rng.getrandbits(62))
        for _ in range(m - n + 1)
    ]
    rng.shuffle(edges)
    check("max-62bit", n, edges)
    # small weights, many ties
    edges = [
        (rng.randrange(n), rng.randrange(n), rng.randrange(10))
        for _ in range(m)
    ]
    check("max-small-weights", n, edges)
    # disconnected: two components, no bridge
    edges = [(i, i + 1, rng.getrandbits(40)) for i in range(999)]
    edges += [(1000 + i, 1001 + i, rng.getrandbits(40)) for i in range(999)]
    check("disconnected", 2000, edges)
    # loops + parallel edges + zero weights
    edges = [(0, 0, 5), (0, 1, 9), (1, 0, 3), (1, 2, 0), (2, 2, 0), (0, 2, 7)]
    check("loops-parallel-zero", 3, edges)
    check("one-vertex", 1, [])
    check("no-edges", 2, [])
    print("all checks passed")


if __name__ == "__main__":
    main()
