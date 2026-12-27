# Day 11

## Part 1

Objective: Get the location of the hard copy of pi from the logistics software

Item Number 2026

Logistics Software has only a single register called the accumulator `acc`

Assembly Language
| Instruction | Definition |
| -- | -- |
| `acc = acc + X` | add X to current value of acc, store back in acc
| `acc = X - acc` | subtract value of acc from X, store back in acc
| `... if acc < Y` | run instruction iff value of acc < Y
| `... if acc > Y` | run instruction iff value of acc > Y

ex. acc = 11
acc = acc + -3 | 11 + -3 = 8
acc = 93 - acc | 93 - 8 = 85

ex. acc = 90
acc = acc + 10 if acc < 100 | 90 < 100 True, 90 + 10 = 100
acc = acc + 10 if acc < 100 | 100 < 100 False, 100

Toy Example
```
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
```

acc = 3545 location ID

### Answer 5083369

## Part 2

Objective: Logistics software takes in a location ID and returns the item number of the item stored there. Figure out every location ID which produces the item number of the hard copy, 2026.

Toy Example Answers
```
412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
```

### Answer 175503000579814