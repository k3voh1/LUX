# Python Practice: Basics, Strings and Arithmetic

**Name:** Kelvin Muya
**Cohort:** 9
**Date submitted:** 06/12/2026

## Overview

This submission contains my solutions to the Python practice exercises on variables, user input, arithmetic operators, string methods, and a small M-Pesa message reader. Every answer is printed with a clear label.

## Project structure

```
.
.
├── shop.py
├── practice.py
├── README.md
└── images/
    ├── practice py result 1.png
    ├── Mpesa_output.png
    └── Shop py results.png
```

## Contents

| Section | Topic | Questions | File |
|---------|-------|-----------|------|
| A | Mama Mboga shop assistant | 1-4 | `shop.py` |
| B | Arithmetic operators | 5-10 | `practice.py` |
| C | String methods | 11-15 | `practice.py` |
| D | M-Pesa message reader | 16-21 | `practice.py` |

## Concepts practised

- **Basics:** variables, `print()`, f-strings, `input()`
- **Arithmetic:** `+ - * / // % **`, `round()`, operator precedence
- **Strings:** `.strip()`, `.title()`, `.lower()`, `.endswith()`, `.find()`, slicing, `.count()`, `.replace()`, `.split()`, `.isdigit()`, `.join()`
- **Mini project:** extracting the transaction code, amount, recipient, balance and cost from an M-Pesa message using only string methods and arithmetic

## How to run

Requires Python 3.

```bash
python shop.py       # interactive: asks for your name, item and quantity
python practice.py   # prints all answers for Sections B, C and D
```

## Sample output

```
### Section A: Mama Mboga shop assistant
![Shop assistant output](images/Shop_py_results.png)

### Section B: Arithmetic operators
![Arithmetic output](images/practice_py_result_1.png)

### Section C: String methods
![String methods output](practice_py_result_1.png)

### Section D: M-Pesa message reader
![M-Pesa reader output](images/Mpesa_output.png)
```

## Notes

- Comments in `practice.py` explain the reasoning behind key answers, such as the operator precedence question (Q10).
- The M-Pesa reader (Section D) works on the sample message provided in the exercise.