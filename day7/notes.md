# Day 7

## Part 1

Objective: Find the coordinates of the SHOVEL

| Instruction | Definition |
| --- | --- |
| X is at 123,456 | X is at coordinates 123,456 |
| Y is -2,+8 from X | Y's coordinates is 123-2,456+8 -> 121,464 |
| Z is between X and Y | Z is halfway between locations X and Y. X at 123,456 and Y at 121,464. Z is at 122,460 |

Toy Example
```
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
```

* SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
* C is -91,+60 from D, but the location of D is unknown.
* D is between E (at 10379,13888) and B (unknown).
* B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
* Now that B and E are known, D must be exactly halfway between them at 10501,13717.
* That means C must be at 10410,13777 (-91,+60 from D).
* Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.

### Answer (19882,18885)

## Part 2

Objective: Find coordinates of the X (the location buried under a giant X)

X is a literal ID, defined only by `NP is +7,-216 from X`. Part 1's forward propagation can't find it: most points have no anchor, and 173 IDs are defined more than once. The duplicates are the key, e.g. `NP is +7,-216 from X` and `NP is +7,-216 from WTRPVS` together mean X = WTRPVS.

Approach: treat every line as a linear equation and solve the whole system.

| Instruction | Equation |
| --- | --- |
| A is at x,y | A = (x,y) |
| B is dx,dy from A | B - A = (dx,dy) |
| Z is between P and Q | 2Z - P - Q = 0 |

Solved with exact Gauss-Jordan elimination (`fractions.Fraction`). No contradictions, X is fully determined, and the same solve reproduces the Part 1 SHOVEL answer (19882,18885) as a sanity check. Midpoints ignore the floor, but the results came out as whole numbers.

### Answer (10222,15567)