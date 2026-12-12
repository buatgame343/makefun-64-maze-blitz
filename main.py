#!/usr/bin/env python3
# Breadth-first search guarantees the shortest path on an unweighted grid.
"""64x64 Maze Runner solver.

Input (stdin): grid lines of '#'(wall), '.'(open), 'S'(start), 'E'(exit).
An optional first line "rows cols" is accepted.
Output: shortest distance on line 1 (-1 if unreachable),
then the grid with the path marked '*'.
"""
import sys
from collections import deque


def solve() -> None:
    lines = [ln.rstrip("\n") for ln in sys.stdin.read().splitlines() if ln.strip()]
    if lines and all(ch.isdigit() or ch.isspace() for ch in lines[0]):
        lines = lines[1:]
    if not lines:
        return
    grid = [list(ln) for ln in lines]
    rows, cols = len(grid), max(len(r) for r in grid)
    for r in grid:
        r.extend("#" * (cols - len(r)))
    start = exit_ = None
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == "S":
                start = (i, j)
            elif grid[i][j] == "E":
                exit_ = (i, j)
    if start is None or exit_ is None:
        print(-1)
        return
    prev = {start: None}
    q = deque([start])
    while q:
        i, j = q.popleft()
        if (i, j) == exit_:
            break
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ni, nj = i + di, j + dj
            if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] != "#" \
                    and (ni, nj) not in prev:
                prev[(ni, nj)] = (i, j)
                q.append((ni, nj))
    if exit_ not in prev:
        print(-1)
        return
    path = []
    cur = exit_
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    for i, j in path[1:-1]:
        grid[i][j] = "*"
    print(len(path) - 1)
    print("\n".join("".join(r) for r in grid))


if __name__ == "__main__":
    solve()
