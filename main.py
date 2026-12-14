"""64-Maze Blitz solver.

Reads the single case file in the input directory (/input, or
$MAKEFUN_INPUT_DIR) and writes one answer per maze to the matching
file in the output directory (/output, or $MAKEFUN_OUTPUT_DIR): the
fewest 4-directional steps from 'S' to 'E', or -1 if unreachable.

The whole input is translated once so every newline becomes a wall
byte; each maze is then sliced out between two padding rows of walls,
giving a flat grid of stride C + 1 in which every neighbour of an
open cell (u - 1, u + 1, u - stride, u + stride) is a valid index
whose byte alone says whether it can be entered.  Search is a
bidirectional breadth-first search, one layer at a time, always
expanding the smaller frontier and marking visited cells in place
with a per-side byte.  Each side's visited cells are exactly the
ball of its frontier distance around its start, so the first step
from one frontier into the other side's ball proves the answer is
the sum of the two frontier distances plus one, and an empty
frontier proves the maze unreachable.  Expanding the smaller
frontier exhausts a start or exit shut in a small pocket without
searching the rest of the maze, and open grids cost two half-radius
diamonds instead of one full-radius diamond.
"""

import os

_WALL = 35  # '#'; the open-cell byte '.' is compared as the literal
# 46 in the search loop, which benchmarks faster than a global lookup
# per neighbour.


def _solve_maze(grid, width):
    g = grid
    start = g.find(b"S")
    target = g.find(b"E")
    g[start] = 1
    g[target] = 2
    # fa is the frontier about to expand, at distance da from its
    # start; fb is the other side's, at distance db.  The roles swap
    # whenever fb is smaller, so one loop serves both sides.
    fa = [start]
    fb = [target]
    da = db = 0
    own = 1
    other = 2
    while fa:
        if len(fb) < len(fa):
            fa, fb = fb, fa
            da, db = db, da
            own, other = other, own
        nxt = []
        append = nxt.append
        for u in fa:
            v = u + 1
            b = g[v]
            if b == 46:
                g[v] = own
                append(v)
            elif b == other:
                return da + db + 1
            v = u - 1
            b = g[v]
            if b == 46:
                g[v] = own
                append(v)
            elif b == other:
                return da + db + 1
            v = u + width
            b = g[v]
            if b == 46:
                g[v] = own
                append(v)
            elif b == other:
                return da + db + 1
            v = u - width
            b = g[v]
            if b == 46:
                g[v] = own
                append(v)
            elif b == other:
                return da + db + 1
        fa = nxt
        da += 1
    return -1


def solve(data):
    # Newlines become walls, so each row's trailing byte blocks the
    # step off either side of the grid.
    data = data.translate(bytes.maketrans(b"\n", b"#"))
    pos = 0
    # T, then a wall byte where the newline was.
    t = 0
    while data[pos] != _WALL:
        t = t * 10 + data[pos] - 48
        pos += 1
    pos += 1
    ans = []
    for _ in range(t):
        rows = 0
        while data[pos] != 32:  # space
            rows = rows * 10 + data[pos] - 48
            pos += 1
        pos += 1
        cols = 0
        while data[pos] != _WALL:
            cols = cols * 10 + data[pos] - 48
            pos += 1
        pos += 1
        width = cols + 1
        end = pos + rows * width
        pad = b"#" * width
        grid = bytearray(pad)
        grid += data[pos:end]
        grid += pad
        pos = end
        ans.append(_solve_maze(grid, width))
    return ans


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
