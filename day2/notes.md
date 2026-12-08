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
2) Based on program, travel to next color waystation
3) Return total distance traveled from start to last waystation (index of last waystation)

### Answer

Total Distance: 3362

## Part 2

Objective: Maximize the total distance by rearranging the program

Order of letters for max distance: r, v, b, g, y, o

1) While program contains same letter of maximum distance
2) Add same letter to new program
3) If program does not contain same letter, choose new letter with next longest distance

### Answer

Total Distance: 5509