# Day 8

## Part 1

Objective: Determine the password given the seed and password parameters: start and length.

Toy Example
```
Seed: abcde
Password start: 60
Password length: 8
```

Algorithm
1. Start from the seed index=0
2. @ step n=1, n letters is copied in reverse
3. Add reversed letters to end of string
4. Increase step by 1 and increase index by 1
5. Repeat steps 2-4 until length of string can contain password
   1. start + length >= len(string)

### Answer Password: kpthpshfkpscgfkp

## Part 2

Objective: Change in the Password start value, now add 100000000000000.

Current algorithm may not work since it's a linear scan, may need to find the repeatable chunks...

### Answer