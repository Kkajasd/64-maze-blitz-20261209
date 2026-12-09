"""64-Maze Blitz solver: shortest 4-directional path S -> E per maze.

Reads the batch from the only file in /input, writes answers to
/output/<same id>.out. Falls back to stdin/stdout when /input is absent
(local sample check only; grading always uses the file paths).

Speed design: the whole input is read once as bytes and split on LF at
C speed. Each maze is laid out as one flat bytearray with a wall border
(the '#' row-join trick gives a stride of C+1 with no per-row Python
loop), and BFS marks visited cells by overwriting them with '#', so the
only per-cell work is a bytearray lookup, a compare, a store and a list
append. Distances are counted level by level, so no distance array is
needed at all; the goal is tested when a neighbour is discovered, so
the search stops the moment 'E' is first reached. Wide levels iterate
over a queue slice (C-level iteration), narrow corridor levels walk by
index (no per-cell slice cost). Measured variants: plain pop-time goal
check, bidirectional BFS (rejected: the level-sum meeting test
overstates the answer when the two frontiers run at different levels),
and a big-int bitmask BFS (rejected: slower than plain BFS on the
practice test). This plain BFS won on every measured case.
"""

import os
import sys


def _solve_one(rows, r, c):
    """Shortest S->E steps in one maze, or -1. rows: list of bytes lines."""
    w = c + 1  # stride: each row is C chars + one '#' separator
    # Flat grid: top wall row, R rows each followed by '#', bottom wall row.
    # b'#'.join puts the separator between rows; one trailing '#' finishes
    # the last row, so every row is exactly w bytes and the borders make
    # out-of-grid steps land on '#' (no wrapping, no row-joining).
    grid = bytearray(b"#" * w + b"#".join(rows) + b"#" + b"#" * w)
    start = grid.find(83)  # 'S'
    goal = grid.find(69)  # 'E'
    grid[start] = 35  # mark visited ('#')
    queue = [start]
    head = 0
    dist = 0
    append = queue.append
    while head < len(queue):
        end = len(queue)
        if end - head >= 16:
            # Wide level: slice iteration is faster than index + increment.
            for p in queue[head:end]:
                n = p - w
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
                n = p + w
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
                n = p - 1
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
                n = p + 1
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
            head = end
        else:
            # Narrow level (corridors): a slice per cell would cost more
            # than the index walk, so iterate by hand.
            while head < end:
                p = queue[head]
                head += 1
                n = p - w
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
                n = p + w
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
                n = p - 1
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
                n = p + 1
                if grid[n] != 35:
                    if n == goal:
                        return dist + 1
                    grid[n] = 35
                    append(n)
        dist += 1
    return -1


def solve(data):
    """Solve a whole batch (bytes) -> output bytes."""
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    append_out = out.append
    for _ in range(t):
        r, c = map(int, lines[idx].split())
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        append_out(str(_solve_one(rows, r, c)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAZE_IN", "/input")
    out_dir = os.environ.get("MAZE_OUT", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = solve(data)
        base = name[:-3] if name.endswith(".in") else name
        with open(os.path.join(out_dir, base + ".out"), "wb") as f:
            f.write(result)
    else:
        # Local sample check only: stdin/stdout when /input is absent.
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
