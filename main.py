"""Minimum spanning tree weight, fast.

Reads the single graph in the input directory (MAKEFUN_INPUT_DIR or
/input) and writes the total weight of a minimum spanning tree, or -1
when the graph is disconnected, to the matching file in the output
directory (MAKEFUN_OUTPUT_DIR or /output).

Kruskal with three speed choices: the whole file is parsed in one
map(int, ...) pass, the edges are ordered by sorting indices against
the weight column (sorted(range(m), key=w.__getitem__), so the sort
compares plain ints and never builds edge tuples), and union-find
uses iterative path halving with union by size and stops as soon as
the tree is complete. A graph with fewer edges than a tree needs is
rejected from the header alone, without parsing the body.
"""

import os


def solve(data):
    head, _, _ = data.partition(b"\n")
    n, m = map(int, head.split())
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    a = list(map(int, data.split()))
    u, v, w = a[2::3], a[3::3], a[4::3]
    order = sorted(range(m), key=w.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        ru = u[i]
        rv = v[i]
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w[i]
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
