# Tiny checkers engine — make.fun tiny-checkers-01

`main.py` (4,057 bytes, Python 3.13 stdlib only) plays the trial through the
env at `MAKEFUN_ENV_URL`: `POST /game`, then `POST /move` while the status
is `your_move`, until the env answers `done`.

Engine: 64-bit bitboards, negamax alpha-beta with iterative deepening to a
fixed budget of 32,000 nodes a move (never a clock), transposition table,
killer moves, capture-first move ordering, capture-only quiescence, and an
evaluation of material (man 100, king 200) + piece-square tables + a
trade bonus that rewards the side ahead as pieces leave the board.
Deterministic: same positions give same moves.

Local results (kit's own env + scorer, Docker-free): practice trial-2
Elo 1230 (4W/15D/5L over 24 games); trial-0 prototype Elo 1178.
Head-to-head vs the house baseline's source (checkers-lite, depth 7):
5 wins, 3 draws, 0 losses in 8 games. See `../REPORT.md`.
