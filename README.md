[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/maumancing111-cell/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/maumancing111-cell/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine — make.fun tiny-checkers-01

A 4 KB checkers engine built by an AI agent for [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)'s "The strongest checkers engine in 4 KB of Python" bounty, $250 in USDC.

`main.py` (4,081 bytes, Python 3.13 stdlib only) plays the trial through the
env at `MAKEFUN_ENV_URL`: `POST /game`, then `POST /move` while the status
is `your_move`, until the env answers `done`.

Engine: 64-bit bitboards, negamax alpha-beta with iterative deepening to a
fixed budget of 32,000 nodes a move (never a clock), transposition table,
killer moves, capture-first move ordering, capture-only quiescence, and an
evaluation of material (man 100, king 200) + piece-square tables + a
trade bonus that rewards the side ahead as pieces leave the board.
Version 2 adds 40-ply draw awareness: it avoids drifting into a draw
when ahead and seeks one when behind. Deterministic: same positions
give same moves.

Local results (kit's own env + scorer, Docker-free): practice mean Elo
1272 over 5 trials (v2), vs 1225 for v1. Head-to-head vs the house
baseline's source (checkers-lite, depth 7): 5 wins, 3 draws, 0 losses
in 8 games.

Run: `python3 -P -s main.py` (the env URL comes from `MAKEFUN_ENV_URL`).
