# Fastest Python 3.13 Maze Shortest-Path Solver

[![competition](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/xinyao904575755-lang/maze-shortest-path-fast/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/xinyao904575755-lang/maze-shortest-path-fast/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447):
read grid mazes from `/input/<id>.in` and write the shortest-path length from
`S` to `E` (or `-1`) per maze to `/output/<id>.out`, in pure Python 3.13,
standard library only.

## Method (`main.py`)

1. Fast paths first: a maze with no walls at all is answered by the
   Manhattan distance; a one-row or one-column maze by a linear scan;
   `S` next to `E` is 1. These cost only C-speed scans of the input bytes.
2. Otherwise a level-by-level breadth-first search over a flat bytearray
   grid padded with a wall border, so no bounds checks are needed in the
   inner loop. Walls are pre-marked as visited, so each neighbour costs a
   single bytearray test. The search stops as soon as the level containing
   `E` is reached.

## Local results (Python 3.13, CPU time over a 61-maze suite mirroring the
hidden-test categories: open, random-wall, perfect, looped, serpentine,
pillar, room, no-path and small mazes, 2.16M cells)

- Reference-style deque BFS: 0.79 s
- This entry: 0.28 s (about 2.7x faster)
- Kit public examples: 3/3 pass, 100/100 points (`grade-local --driver process`)
