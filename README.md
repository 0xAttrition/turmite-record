# A 4-state turmite that halts after 6,355,466 steps

```
1RB1RC_0TA0RD_1RA1PC_---1LA
```

A relative-turn turmite on the square grid, 4 states, 2 colours, starting on an all-white grid. It halts after **6,355,466 steps**, with 239,389 black tiles left.

The best known value for 4 states, 2 colours, relative movement, 2D was **287,251** (`1PB0TD_0RA0PC_1PZ0TB_1PA0PA`). It is in the [GollyGang table](https://github.com/GollyGang/ruletablerepository/wiki/TwoDimensionalTuringMachines) as far back as May 2010 ([Wayback snapshot of the Google Code page, 2010-05-25](http://web.archive.org/web/20100525131543/http://code.google.com/p/ruletablerepository/wiki/TwoDimensionalTuringMachines)) and on the [bbchallenge wiki](https://wiki.bbchallenge.org/wiki/Terminating_Turmite).

## Check it

```
python sim.py
python sim.py 1PB0TD_0RA0PC_1PZ0TB_1PA0PA
```

```
1RB1RC_0TA0RD_1RA1PC_---1LA: halts after 6,355,466 steps
black tiles at the end: 239,389, visited x -403..230, y -255..311
1PB0TD_0RA0PC_1PZ0TB_1PA0PA: halts after 287,251 steps
```

Same step counting for both: the halting step counts. `sim.py` has no dependencies and takes a few seconds.

## Notation

One block per state (A, B, C, D), each with two transitions: on white, then on black. A transition is write colour (0/1), turn (P straight, R right, T u-turn, L left), next state. `---` is the missing transition: reading it halts. In GollyGang's format the same machine is:

```
{{{1,2,1},{1,2,2}},{{0,4,0},{0,2,3}},{{1,2,0},{1,1,2}},{{0,0,0},{1,8,0}}}
```

Found in December 2026 by a random search over 4-state machines, then re-run with a separate simulator.
