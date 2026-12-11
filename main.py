#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz - fastest solver (make.fun).

Packed-key Kruskal. Every edge becomes one Python int,
``key = w << 32 | u << 16 | v`` (n <= 50,000 < 2**16, w < 2**62), so
sorting the edges is a single C-level Timsort over plain ints - no
tuples, no key function, no comparisons in Python. Union-find runs
inline in the scan loop (path halving + union by size), and the scan
stops the moment n-1 edges are taken, so on a connected graph the
heavy tail of the sorted list is never touched.

Why Kruskal and not Prim/Boruvka here: m <= 100,000 is sparse, the
sort is done entirely in C, and the Python-level work is one pass
over the cheapest edges only. A heap-based Prim pays a Python-level
push/pop per relaxation; Boruvka rescans all edges per phase.

Exact Python ints throughout: the answer can pass 2**63 (the brief's
tests reach ~9.1e22), so no floats anywhere. Self-loops are dropped
while packing; parallel edges are kept (the cheapest wins naturally).
Disconnected graphs answer -1; a single vertex answers 0.

File I/O only: reads the one file in /input, writes /output/<id>.out.
Standard input is closed and standard output is not read in grading.
For local runs, MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the
two directories.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    # Pack each non-loop edge into one int: weight in the high bits so
    # the natural int order is exactly Kruskal's edge order.
    keys = [
        w << 32 | u << 16 | v
        for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
        if u != v
    ]
    if len(keys) < n - 1:  # loops ate the edge budget: cannot connect
        return -1
    keys.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for key in keys:
        u = (key >> 16) & 65535
        v = key & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += key >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
