# Day 9

## Part 1

Objective: Find all possible traces on the damaged mainboard

Traces always connect in 2 directions

| Trace | Name | Definition | microseconds to print |
| -- | -- | -- | -- |
| # | obstruction | no traces pass through | n/a |
| . | damaged | unknown shape trace | n/a |
| \| | vertical | connects to tiles above and below | 2 |
| - | horizontal | connects to tiles left and right | 3 |
| F | corner1 | connects to tiles down and right | 5 |
| 7 | corner2 | connects to tiles down and left | 7 |
| L | corner3 | connects to tiles up and right | 11 |
| J | corner4 | connects to tiles up and left | 13 |

Actual print time of tile = base print time * position factor

Position Factor = 1 + 1 for each tile between current tile and top edge of board + 1000 for each tile between current tile and left edge of board

= 1 + 1(deltay) + 1(deltax)

Toy Example
```
...#..
......
F...F.
L..7..
......
...#..
```

Toy Out
```
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
```

290521 microseconds total to print

Pseudocode
Get length of grid, length of grid[0]
Search each cell of grid
if current cell is #, continue
if current cell is ., figure out if it faces 2 directions, then figure out trace
else leave current cell as .

Mini In
```
...
.#.
...
```

Mini Out
```
F-7
|#|
L-J
```
  base_print * (1 + 1000(x) + 1(y))
F: 5 * (1 + 1000(0) + 1(0)) = 5
-: 3 * (1 + 1000(1) + 1(0)) = 3 * 1001 = 3003
7: 7 * (1 + 1000(2) + 1(0)) = 7 * 2001 = 14007
5 + 3003 + 14014 = 17015

|: 2 * (1 + 1000(0) + 1(1)) = 4
|: 2 * (1 + 1000(2) + 1(1)) = 2 * 2002 = 4004
4 + 4004 = 4008

L: 11 * (1 + 1000(0) + 1(2)) = 11 * 3 = 33
-: 3 * (1 + 1000(1) + 1(2)) = 3 * 1003 = 3009
J = 13 * (1 + 1000(2) + 1(2)) = 13 * 2003 = 26039
33 + 3009 + 26039 = 29081

17015 + 4008 + 29081 = 50104

50104 microseconds total to print


Toy Large

1853455 microseconds total to print

Needed to adjust for remaining neighbor cells when cells were updated.

### Answer 7917554176 microseconds total to print

## Part 2

Objective: Update all remaining damaged traces on mainboard to create a single connected circuit.

### Answer 8650695882 microseconds total to print