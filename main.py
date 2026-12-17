#!/usr/bin/env python3
"""Fastest Python 3.13 maze shortest-path solver.

Reads the mazes from /input/<id>.in (one file, several mazes separated by
exactly one empty line, no count line) and writes one answer line per maze
to /output/<id>.out: the fewest 4-direction moves from S to E, or -1.

Method (plain breadth-first search, tuned for CPU time):
- Fast paths first: a maze with no walls at all is answered by the
  Manhattan distance; a one-row or one-column maze by a linear scan;
  S next to E is 1. These cost only C-speed scans of the input bytes.
- Otherwise a level-by-level BFS over a flat bytearray grid padded with a
  wall border, so no bounds checks are needed in the inner loop. Walls are
  pre-marked as visited, so each neighbour costs a single bytearray test.
  The search stops as soon as the level containing E is reached.
"""

import os
import sys

# translate table: '#' -> 3 (wall / already visited), everything else -> 0
_TABLE = bytearray(256)
_TABLE[ord('#')] = 3
TABLE = bytes(_TABLE)


def solve_maze(rows):
    """rows: list of byte strings, one per grid row. Returns the answer."""
    R = len(rows)
    C = len(rows[0])
    flat = b''.join(rows)
    s = flat.find(b'S')
    e = flat.find(b'E')
    if R == 1 or C == 1:
        a, b = (s, e) if s < e else (e, s)
        if b'#' in flat[a + 1:b]:
            return -1
        return b - a
    sr, sc = divmod(s, C)
    er, ec = divmod(e, C)
    if abs(sr - er) + abs(sc - ec) == 1:
        return 1
    if b'#' not in flat:
        return abs(sr - er) + abs(sc - ec)
    # Padded grid: one wall border all round, walls pre-marked as visited.
    W = C + 2
    wall = flat.translate(TABLE)
    parts = [b'\x03' * W]
    for i in range(R):
        parts.append(b'\x03' + wall[i * C:(i + 1) * C] + b'\x03')
    parts.append(b'\x03' * W)
    seen = bytearray(b''.join(parts))
    s = (sr + 1) * W + sc + 1
    e = (er + 1) * W + ec + 1
    seen[s] = 1
    cur = [s]
    d = 0
    while cur:
        nxt = []
        d += 1
        for u in cur:
            v = u - 1
            if not seen[v]:
                seen[v] = 1
                nxt.append(v)
            v = u + 1
            if not seen[v]:
                seen[v] = 1
                nxt.append(v)
            v = u - W
            if not seen[v]:
                seen[v] = 1
                nxt.append(v)
            v = u + W
            if not seen[v]:
                seen[v] = 1
                nxt.append(v)
        if seen[e]:
            return d
        cur = nxt
    return -1


def main(argv):
    in_dir = (argv[1] if len(argv) > 1 else
              os.environ.get('MAKEFUN_INPUT_DIR', '/input'))
    out_dir = (argv[2] if len(argv) > 2 else
               os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    answers = []
    for block in data.split(b'\n\n'):
        rows = block.split(b'\n')
        if rows and rows[-1] == b'':
            rows.pop()
        if rows:
            answers.append(str(solve_maze(rows)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(os.path.join(out_dir, out_name), 'wb') as f:
        f.write(('\n'.join(answers) + '\n').encode())
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
