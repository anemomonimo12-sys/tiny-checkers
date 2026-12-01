# Tiny checkers engine

A checkers engine in one file of Python (at most 4,096 bytes): alpha-beta
search to a fixed node budget with a transposition table, capture-first
move ordering, quiescence through forced captures, and material plus
piece-square evaluation. It plays the make.fun env at MAKEFUN_ENV_URL.

No clock, no randomness: the same position always gives the same move.
