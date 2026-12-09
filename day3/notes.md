# Day 3

## Part 1

Objective: Get total count of squares (trees (#) forming squares) given a grid

To qualify as a square:
1) you need corners: top left, bottom left, top right, bottom right
2) top and bottom left, top and bottom right: same x's, different y's
   * columns
3) top left and right, bottom left and right: same y's different x's
   * rows

How do I find unique squares and not repeat?

### Answer

390 squares

## Part 2

Objective: Now squares can be rotated. Get total count of squares (trees (#) forming squares) given a grid.

Account for offset of trees (#)

### Answer

2408 squares