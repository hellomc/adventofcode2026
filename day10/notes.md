# Day 10

## Part 1

Objective: Multiply the minimum number of instructions for each robot to reach their shelter

How do I separate each map/region? Do I need to count the number of maps/regions? Number of robots?

Each group of robots belongs to a region.
Single robot gets single instruction to move up, donw, left, or right.
Determine the fewest (minimum) number of instructions to move all robots to shelters.
Robots only can stand on paths (.) or shelters (S)
Robots cannot share path (.) or shelter (S) with another robot

| Symbol | Description |
| -- | -- |
| . | paths |
| # | crystals |
| @ | robots |
| S | shelters |

```
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
```
3 robots: left, middle, right
Left: `DDDDRRRR` = 8
Middle: `RRRRDDDD` = 8
Right: `DDDDRRUURRDD` = 12
8 + 8 + 12 = 28
28 instructions total

```
#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################
```
4 robots
36 instructions total

```
#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
```
3 robots
48 instructions total

For all regions
28 * 36 * 48 = 48384

### Answer 31585075200

## Part 2

### Answer