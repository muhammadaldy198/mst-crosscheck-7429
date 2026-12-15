# Minimum Spanning Tree Blitz solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/muhammadaldy198/mst-crosscheck-7429/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/muhammadaldy198/mst-crosscheck-7429/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Bounty: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

Reads one graph from the input directory and writes the minimum spanning
tree weight, or -1 when disconnected. Pure standard library Python.

Mechanisms: flat C-scanner parse without the json package import,
connectivity-first proof for sparse short-line inputs, isolated-vertex
shortcut, exact star certificate, dense light-tranche Kruskal with
cross-component rescue, small-weight bucket Kruskal, negative-size
union-find, and a plain-attach union-find for sparse laid-path shapes.
