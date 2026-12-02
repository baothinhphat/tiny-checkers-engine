# Tiny Checkers

A compact English-draughts engine in one Python file (`main.py`, standard
library only, at most 4,096 bytes). Bitboard alpha-beta with iterative
deepening, a transposition table, killer/history move ordering, capture
quiescence and a material + piece-square evaluation. It plays through the
make.fun env at `MAKEFUN_ENV_URL` and searches to a fixed depth / node
budget, never to a clock, so replays play the same moves.

Run: `MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py`

## Strategy

Search deepens by piece count (depth 7 with 18+ pieces, 8 with 12+, 9
below that) under a fixed 15,000-node budget per iteration, so the last
complete depth always stands. Kings are valued at 200, men at 100, with
advancement, centre and back-rank terms and endgame trade scaling.

## Testing

Local trials on the kit's practice sets gave a mean Elo around 1,236
(starter: 294), with think time about 140s of the 360s trial budget and
a slowest move under 0.6s. The engine beat the checkers-lite baseline
proxy by roughly 550 Elo in the same local setup.
