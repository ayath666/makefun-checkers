# Tiny checkers engine (4 KB)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ayath666/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ayath666/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An original 8x8 English draughts engine in a single `main.py` (under
4,096 bytes), standard library only, built for the [make.fun bounty tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201). It plays the make.fun env protocol
(`POST /game`, `POST /move`) for up to 24 games a trial.

## How it plays

- Negamax alpha-beta with iterative deepening (depths 2-12) under a
  fixed node budget (15,000 nodes/move), so play is deterministic:
  no clock, no unseeded randomness, replay-safe.
- Transposition table, capture/promotion move ordering.
- Capture-only quiescence search past the depth limit.
- Evaluation: material (man 100, king 175), man advancement,
  centralisation, back-rank guard, king centralisation, and an
  endgame term that rewards the side ahead more as pieces come off.
- A lone legal move is played at once, without searching.

## Rules

OpenSpiel dialect: compulsory captures (free choice among them),
multi-jumps with the same piece, crowning ends the move, no move loses.
A man steps/captures diagonally forward; a king in all four diagonals.

## Run

    MAKEFUN_ENV_URL=http://store:8080 python3 main.py

## Licence

MIT, see LICENSE.
