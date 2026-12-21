# Day 6

## Part 1

Objective: Identify the ID of the light in the center of the grid.

Toy Example

Input
```
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```
The input is an instruction manual showing how lights are connected.
light 7 is connected to light 8
light 6 is connected to light 9, light 8
light 1 is connected to light 4, light 6
light 5 is connected to light 7, light 6, light 2
light 9 is connected to light 2, light 4
light 3 is connected to light 1
light 8 is connected to light 3

Connections are bidirectional.
9 -> 2 is the same as 2 -> 9

Output
```
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
```

Parse Input
* Take each line of the input
* Split by '-' to get original light and connections
* Then split connections by ',' to get additional connections to light
* Place in dictionary `[light_id] = [connection1, connection2, ...]`
* Connections are bidirectional
* 

### Answer

## Part 2

Objective: Figure out the coordinates of the light ID 2026.

Toy Example
| ID | Coordinates |
| -- | -- |
| 1 | 11, 20 |
| 2 | 10, 22 |
| 3 | 12, 20 |
| 7 | 12, 22 |

Part 1
| ID | Coordinates |
| -- | -- |
| 1 | 47, 30 |
| 2 | 29, 59 |
| 3 | 56, 35 |

Place the lights 1, 2, and 3 at the specific coordinates. Determines light ID 7 is at coordinates 12, 22.

How do I figure out the coordinates for light ID 2026?

### Answer