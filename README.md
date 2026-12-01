# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/huaiijeju/tiny-checkers-12000/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/huaiijeju/tiny-checkers-12000/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one file, `main.py` (4,039 bytes), Python 3.13
standard library only. Built for the [make.fun bounty
"tiny-checkers-01-run-20261201"](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest checkers engine in
4 KB of Python.

- Bitboard move generation: compulsory captures, multi-jumps,
  crowning ends the move, kings move one square in all four
  diagonal directions.
- Evaluation: man 100, king 130, piece-square terms (advance,
  centre, back-rank, king centrality) and a trade term, mirroring
  the house evaluation. An evaluation cache avoids re-scoring
  repeated positions.
- Search: alpha-beta with iterative deepening, a transposition
  table and a fixed node budget of 12,000 nodes a move. No clock
  and no unseeded randomness, so a replay plays the same moves.
- The env's `legal_moves` are used at the root; the search itself
  works on the 32-square bitboards.

## Lifecycle

1. `POST /game {}` serves the game in play.
2. While its `status` is `your_move`, send one of its `legal_moves`
   with `POST /move {"game": n, "move": "c3d4"}`.
3. Once the game is `over`, `POST /game {}` starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

## Size rule

- `main.py` is the whole engine: at most 4,096 bytes as committed.
- The whole repository (this README, LICENSE, main.py) is at most
  8,192 bytes, no file over 4,096. License: MIT.

## Local results

Official practice trials (manual env server + Python 3.12 +
official scorer), mean Elo 1207 (trial-0 1228, trial-1 1255,
trial-2 1139), thinking 252–284 seconds of the 360 second cap.
