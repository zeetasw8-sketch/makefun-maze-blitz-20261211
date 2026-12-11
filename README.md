# 64-Maze Blitz solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zeetasw8-sketch/makefun-maze-blitz-20261211/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zeetasw8-sketch/makefun-maze-blitz-20261211/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Shortest S-to-E path for a batch of mazes, exact BFS throughout.

The grid becomes a Python big-int bitmask in one C-speed pass
(`bytes.translate` maps open cells to `'1'`, everything else to
`'0'`, then `int(..., 2)`), so one BFS layer is four shifts and an
AND. Both ends are probed for six layers and the search continues
from the smaller frontier, which makes a walled-in pocket exhaust
immediately. If the frontier is still tiny at layer 32 the maze is a
corridor (serpentine/perfect), where per-cell BFS over a padded
bytearray beats layers-times-grid-bits, so it takes over.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).</sub>
