# 64-Maze Blitz — Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kkajasd/64-maze-blitz-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kkajasd/64-maze-blitz-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Shortest 4-directional path (`S` → `E`) for a batch of grid mazes, written
for speed: plain BFS over one flat bytearray per maze.

## How it works

- The batch is read once as bytes from the only file in `/input` and split
  on LF (C speed). Answers go to `/output/<same id>.out`.
- Each maze is laid out as a flat bytearray with a `#` border. Rows are
  joined with a single `#` separator (stride `C+1`), so stepping off any
  edge lands on a wall — no wrapping, no row-joining, no bounds checks.
- BFS marks visited cells by overwriting them with `#` in the grid itself,
  so there is no separate visited or distance array; distance is counted
  level by level and the search returns the moment `E` is discovered.
- Wide levels iterate over a queue slice; narrow corridor levels walk by
  index, whichever is cheaper for that level.
- Standard library only, no network, no subprocesses, no sleeping — pure
  CPU work. Falls back to stdin/stdout only when `/input` is absent (local
  sample check; grading always uses the file paths).

## Local check

```sh
python3 main.py < sample.txt   # sample check (stdin fallback)
```

## License

MIT — see `LICENSE`.
