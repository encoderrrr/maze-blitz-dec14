# maze-blitz-dec14

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/encoderrrr/maze-blitz-dec14/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/encoderrrr/maze-blitz-dec14/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [make.fun "64-Maze Blitz: Fastest Python Solver Wins" bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## The solver

`main.py` (Python 3.13, standard library only) reads the single case
file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes one answer per
maze to the matching file in `/output` (or `$MAKEFUN_OUTPUT_DIR`):
the fewest 4-directional steps from `S` to `E`, or `-1` when `E`
cannot be reached.

The whole input is translated once so every newline becomes a wall
byte; each maze is then sliced out between two padding rows of walls,
giving a flat grid whose stride is `C + 1` and in which every
neighbour of an open cell (`u - 1`, `u + 1`, `u - stride`,
`u + stride`) is a valid index whose byte alone says whether it can
be entered — no bounds checks, no row/column pairs, no dictionaries
or sets. `S` and `E` are located with the C-speed `bytearray.find`.

Search is a bidirectional breadth-first search, one layer at a time,
always expanding the smaller frontier. Visited cells are marked in
place in the grid bytearray with a per-side byte, so the common
neighbour test is a single byte comparison. The two visited balls are
exact (every cell within the frontier distance of its side), so the
first step from one side's frontier into the other side's ball proves
the answer is the sum of the two frontier distances plus one; an
empty frontier proves the maze is unreachable. Expanding the smaller
frontier means a start or exit shut in a small pocket is exhausted
without searching the rest of the maze, and open grids are searched
as two half-radius diamonds instead of one full-radius diamond. The
program is deterministic and uses no network.
