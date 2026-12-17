[![make.fun](https://make.fun/badge/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af.svg)](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af)
[![Rank](https://make.fun/badge/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af/piratedyan-02/makefun-minesweeper-logic-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af)
[![Reward](https://make.fun/badge/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af/piratedyan-02/makefun-minesweeper-logic-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af)

# Minesweeper Logic Blitz: Fastest Safe-Cell Solver

Entry for the make.fun bounty **"Minesweeper Logic Blitz: Fastest Safe-Cell Solver"**
($10, https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af), by @piratedyan-02.

`main.py` (Python 3.13, stdlib only) reads a batch of partial Minesweeper
boards — from `/input/<id>.in` to `/output/<id>.out`, or stdin to stdout for
the public sample — and prints, per board, `MINES SAFE`: the counts of
unknown cells that must be mines and must be safe across all placements of
exactly M mines consistent with every revealed digit.

Method: frontier cells (unknowns next to a digit) split into independent
components via shared digit constraints; each component is enumerated with
degree-ordered backtracking and constraint pruning, recording per-cell
possible values by mine count; components plus free (non-frontier) cells are
then combined against the exact total M. Deterministic, no network.

Verified 2026-12-17: public sample outputs `2 1` / `1 0`; 300 random small
boards match brute force; random 12x12 boards solve in ~1 ms each.

Status: prepared, not submitted. Handed-over entry (graded and ranked but
ineligible for the prize) needing the user's explicit approval and Phantom
signing with wallet BZqfVCmQQptUSuoCRB4dSgyiYzkkBqPvZ2HgiJWx25Cp; the $1.85
USDC entry fee also needs the user's decision.
