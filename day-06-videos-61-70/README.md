# Python Problem Solving — Day 06 (Videos 61–70)

**Course:** [Elzero's Python Course documentation](https://github.com/PhilopaterHany/Python-Course)  
**Challenge level:** Hard / Challenging only  
**Problems:** 6 independent problems + 1 Predict-the-Output bonus  
**Cumulative scope:** Videos 1–70

## New topics verified in the lesson source files

- **61–62:** combined `*args` and `**kwargs`; local vs global scope and the `global` keyword.
- **63–64:** recursion with base cases and slicing, lambda expressions.
- **65–66:** opening files, file modes, paths; `.read()`, `.readline()`, `.readlines()`.
- **67–68:** `.write()`, `.writelines()`, append, `.seek()`, `.tell()`, `.truncate()`.
- **69:** `all()`, `any()`, `bin()`, `id()`.
- **70:** `sum()`, `round()`, `range()`, `print(sep=..., end=...)`.

## Rules

1. **No easy problems.** Reason through the problem yourself; no finished solutions are included.
2. You may use concepts from all **previous** videos, not only today's ten.
3. Do **not** use concepts from videos **71 onward** as a required dependency.
4. The output must be computed from the input, not copied or hardcoded.
5. Keep the provided input data unchanged unless a requirement explicitly asks to mutate it.
6. For file problems, work only with files inside the problem folder, and run the script from that directory.
7. Record reasoning, tests, and what you learned in each problem's README.
8. When you find a second approach, create `solution_2.py` and explain the difference.

## Problems

| # | Challenge | Difficulty | Main Focus |
|---|---|---|---|
| 01 | [Log File Severity Report](01-log-file-severity-report/README.md) | Hard | file `.readlines()`, nested data parsing, `all()`, `any()`, `sum()`, sets |
| 02 | [Inventory Journal Writer](02-inventory-journal-writer/README.md) | Hard | file `.read()`, `.readline()`, `.writelines()`, append, `seek(0)` |
| 03 | [Recursive Run Compressor](03-recursive-run-compressor/README.md) | Challenging | recursion, base cases, string slicing, functions, case-sensitivity |
| 04 | [Scoped Access Audit](04-scoped-access-audit/README.md) | Challenging | `global` vs local scope, `*args`, `**kwargs`, loops, dict/set policy |
| 05 | [Lambda Billing Checks](05-lambda-billing-checks/README.md) | Hard | lambda, `all()`, `any()`, `sum()`, `round()`, `bin()`, `range()` |
| 06 | [Release File Compiler](06-release-file-compiler/README.md) | Capstone · Challenging | file I/O, functions, sets, sorting, scope, `all()` and `any()` |
| 07 | [Predict the Output — File Cursor, Recursion & Built-ins](07-predict-the-output/README.md) | Bonus · Challenging | file cursor `read`/`seek`/`tell`, recursion, lambda, `all()`, `any()`, `sum()` |

## How to use

1. Move this **entire day folder** into the root of your `python-problem-solving` repository.
2. Open one numbered problem folder and read its `README.md`.
3. Edit `solution_1.py`; complete every TODO yourself.
4. Run scripts from their problem folder, especially if sample `.txt` files are supplied:

```bash
cd day-06-videos-61-70/01-problem-folder
python3 solution_1.py
```

5. Check the expected output and test the listed edge cases.
6. Write your reasoning in the problem's README, then commit your own solutions to GitHub.

The problems are original practice exercises; any domain simulation is illustrative, not a production-grade security or billing implementation.
