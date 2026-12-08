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
