[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tung8089/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tung8089/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-engine

A checkers engine in 4 KB of Python for make.fun's tiny-checkers-01
competition (English draughts, OpenSpiel dialect).

`main.py` is the whole engine: bitboard move generation with compulsory
multi-jumps, negamax with alpha-beta, a transposition table, capture-only
quiescence, and iterative deepening under a fixed node budget (8,000
nodes a move), so every replay plays the same moves. It talks to the
env at `$MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and nothing else.
No model calls, no clock in the search.

Run locally against the kit's env with the makefun CLI:

    node cli/makefun.mjs grade-local --kit <kit> --bot . --driver process --instances 1
