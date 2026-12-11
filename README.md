# MST Blitz Solver

Entry for the make.fun bounty **[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)**.

[![Bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Mulyana01/mst-solver-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Mulyana01/mst-solver-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

## How it works

A single Python program (`main.py`, Python 3.13, standard library only) that
prints the exact total weight of a graph's minimum spanning tree, or `-1`
when the graph is not connected. It reads the graph from `/input/<id>.in`
(first line `n m`, then `m` lines `u v w`, weights up to 2^62) and writes
the answer to `/output/<id>.out`.

Kruskal's algorithm with the constant factors squeezed:

- All integers are parsed in one C-speed `map(int, data.split())` pass, and
  the edge columns are taken as strided slices — no per-edge Python parsing.
- Edges are ordered by an index sort keyed on the weight list, which beats
  sorting `(w, u, v)` tuples; when every weight is small (the
  repeated-weight case), edges are bucketed by weight in linear time.
- Union-find is iterative with path halving and union by size; the scan
  stops as soon as `n - 1` edges are taken. Weights and the total are exact
  Python integers, so answers past 2^63 are fine.

## Run

```sh
mkdir -p out
MAKEFUN_INPUT_DIR=<input-dir> MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Without the environment variables it uses `/input` and `/output`, as the
bounty harness does.

## License

MIT — see [LICENSE](LICENSE).
