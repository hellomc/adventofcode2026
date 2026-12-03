# Day 2

## Part 1

Objective: How far will current program go

Facts
* 6 color waystations:
  * red (r)
  * orange (o)
  * yellow (y)
  * green (g)
  * blue (b)
  * violet (v)
* puzzle input is robots program
  * each letter tells robot where to go next
  * string of letters containing above 6 colors in 1 single line
* !Important: The path is roygbv repeating over and over

Pseudocode
1) Parse input and store in list
2) Find starting point index, in this case 'r', in list
3) Update path of waystations to start from starting point index
4) Based on program, travel to next color waystation
5) Return total distance traveled from start to last waystation (index of last waystation)

### Answer

## Part 2

### Answer