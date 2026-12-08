"""Run a relative-turn turmite (2D, 2 colours) until it halts.

    python sim.py                                   # the 6,355,466-step ant
    python sim.py 1PB0TD_0RA0PC_1PZ0TB_1PA0PA       # the old record, 287,251

Notation (bbchallenge style): one block per state A, B, C, D, each with two
transitions, "on white" then "on black". A transition is
    write colour (0 white, 1 black), turn (P straight, R right, T around, L left), next state.
"---" is a missing transition: reading it halts. A transition into state Z also halts.

Each step: read the tile, write the colour, turn, move one tile forward, switch state.
The step that halts is counted (both conventions give 287,251 for the old record).
"""
import sys

code = sys.argv[1] if len(sys.argv) > 1 else "1RB1RC_0TA0RD_1RA1PC_---1LA"

rules = []
for block in code.split("_"):
    for t in (block[:3], block[3:]):
        rules.append(None if t == "---" else (int(t[0]), "PRTL".index(t[1]), None if t[2] == "Z" else ord(t[2]) - 65))

dx, dy = (0, 1, 0, -1), (-1, 0, 1, 0)
black = set()
x = y = heading = state = 0
steps = 0
minx = maxx = miny = maxy = 0
while True:
    steps += 1
    colour = 1 if (x, y) in black else 0
    rule = rules[state * 2 + colour]
    if rule is None:
        break
    write, turn, nxt = rule
    if write:
        black.add((x, y))
    else:
        black.discard((x, y))
    heading = (heading + turn) % 4
    x += dx[heading]
    y += dy[heading]
    minx, maxx, miny, maxy = min(minx, x), max(maxx, x), min(miny, y), max(maxy, y)
    if nxt is None:
        break
    state = nxt

print(f"{code}: halts after {steps:,} steps")
print(f"black tiles at the end: {len(black):,}, visited x {minx}..{maxx}, y {miny}..{maxy}")
