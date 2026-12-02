# Day 1

## Part 1

Objective: Find the 3 most common IDs and get their product.

Pseudocode
1) Read input line by line of int ID
2) Place int ID in list
3) Go through each ID in list, create frequency dictionary key = ID, value = countID
4) Sort dictionary by value in descending order.
5) Get first 3 keys/IDs.
6) Multiply all 3 IDs.
7) Return product.

Toy Example
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76

Top 3 IDs: 76, 57, and 43
Product: 186276

### Answer
P1 Answer: 126865256

From top 3 IDs: [818, 764, 203] based on p1.txt.

## Part 2

Objective: Find the 3 least common IDs and get their product.


Reuses same input.


Just need to update order of counting from descending to ascending.


Toy Answer: 193050

From bottom 3 IDs: [55, 45, 78] based on toy.txt.

### Answer

P2 Answer: 22929900

From bottom 3 IDs: [179, 525, 244] based on p1.txt.

## Time to Solve
Approximately 30 min - 1 hour

## Additional Thoughts
If I couldn't use Counter, how would I implement counting the frequency of values with a dictionary?

### Refactored
* Added function solve to encapsulate the repeated methods: 1) read input file 2) get most/least frequent IDs 3) get product of IDs from step 2 4) print out results in readable format. Replaced 4 repeated blocks of code.
* Removed init object
* Ended each `except` with `raise` to stop program when there is an error
* Replaced `input` with `ids` because it shadows a built-in
* `list` type now specifies hint of using `list[int]`