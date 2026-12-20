# Day 5

## Part 1

Objective: Get the sum of every DISTINCT number that can be reached with at most 3 button presses

Toy Example \
Input Buttons \
`[9] [*9] [/2] [1->9] [oct] [bksp]`

Expected Values: Buttons
```
0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
```

Sum: 4268

Each operation does something different
| Op | Definition |
| -- | -- |
| [#] | append value to current value |
| [*#] | multiply current value by given value |
| [/#] | divide current value by given value |
| [oct] | replace decimal value with octal value |
| [bksp] | remove rightmost digit, if removing last digit, replace with 0 |

Key part here is only sum the DISTINCT numbers that are produced.

Used Claude for assistance.

### Answer 23691

## Part 2

Objective: Find every number with given buttons. Display at most 4 digits on microwave. If button causes the value to be displayed to be longer than 4 digits, then that button does nothing.

Toy Example
Same input, now using any number of button presses.
Sum of every distinct number is 35332647

### Answer 41317490
