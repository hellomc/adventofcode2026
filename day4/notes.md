# Day 4

## Part 1

Objective: Sum the total number of required instructions. Every barcode in given list has a minimum number of instructions to reproduce the barcode.

Pseudocode
1) Figure out shortest sequence of instructions, the different colors

Toy Example\
rgbrgbrgbr\
?rv\
o??v???y\
??bg?v??\
??b?????\
???

`rgbrgbrgbr`
* uses 3 instructions/colors: r, g, b
* repeats 3 times, then ends with an r
* minimum is 3

`?rv`
* ? can be any color but most likely the ones already present
* uses 2 instructions/colors: r, v
* how to know order is `vr`
* minimum is 2

`o??v???y`
* uses 3 instructions/colors: o, v, y
* how to know order is `ovyvo`
* minimum is 5

`??bg?v??`
* uses 3 instructions/colors: b, g, v
* how to know order is `bvbg`
* minimium is 4

`??b?????`
* uses 1 instruction/color: b
* repeats `b`
* minimum is 1

`???`
* all letters are illegible, so can use 1 instruction: r
* repeats `r`
* minimum is 1

Sum of Minimum Instructions for Each Barcode:
3 + 2 + 5 + 4 + 1 + 1 = 16


Insight: the answer is the shortest repeating block (smallest period `p`). Two known letters conflict if they sit in the same slot (`index % p`) but differ; `?` never conflicts. Try `p = 1, 2, 3...` and take the first that fits.

### Answer

7968

## Part 2

Objective: Remove all newlines/whitespace so the input is one long barcode, then find the shortest sequence of instructions to reproduce it.

Same `min_period` logic on the joined string. Toy example gives 16 (`rrovbrgogryybvro`).

### Answer

1978