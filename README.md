# Tiny Maze — Fewest Python Bytes

[![make.fun bounty](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/rorkyendo/tiny-maze-fewest-bytes/rank.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/rorkyendo/tiny-maze-fewest-bytes/reward.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Breadth-first search for the fewest 4-direction steps from `S` to `E`
in each maze, golfed for the make.fun bounty
[Tiny Maze Shortest Path](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d), where the
smallest compressed repository that passes every hidden test wins.

The trick: each maze is flattened into one string padded with a wall
border, so the four neighbours of cell `x` are just `x+1`, `x-1`,
`x+w`, `x-w` with no bounds checks and no row wrap. A dict doubles as
the visited set and the distance table; its key list is the BFS queue,
appended to while it is iterated. Unreachable exits fall out of
`dict.get` as `-1`.

Verified on the kit's three public examples (including the 13-maze
practice set, answers up to 5048) and fuzzed against a naive BFS.

## Run

The grader places one `<id>.in` file in `/input`; the program writes
the answers, one per line, to `/output/<id>.out`.

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

No dependencies, no network. Python 3.13, standard library only.

## Layout

```text
main.py                 entrypoint: BFS shortest paths, golfed
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
