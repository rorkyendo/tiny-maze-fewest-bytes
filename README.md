# Tiny Maze — Fewest Python Bytes

[![make.fun bounty](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/rorkyendo/tiny-maze-fewest-bytes/rank.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/rorkyendo/tiny-maze-fewest-bytes/reward.svg)](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Golfed BFS for [Tiny Maze Shortest Path](https://make.fun/c/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d):
each maze is flattened into one wall-padded string, so neighbours of
cell `x` are `x+1`, `x-1`, `x+w`, `x-w` — no bounds checks, no row
wrap. A dict is both visited set and distance table; its key list is
the queue, appended to while iterated. Unreachable exits give `-1`
via `dict.get`. Reads the one `/input/<id>.in`, writes answers to
`/output/<id>.out`. Verified on the kit examples, fuzzed vs naive BFS.
