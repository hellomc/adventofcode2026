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

### Answer