# Problem 06 — Release File Compiler

**Day:** 06 · **Difficulty:** Capstone · Challenging · **Topics:** file I/O, functions, sets, sorting, scope, `all()` and `any()`  
**Status:** Not solved

## Problem Description

A deployment pipeline maintains three plain-text files of routes. Produce a deployment report without modifying the input lists or their source files.

## Given

The starter file includes the exact given data. Also provided: `routes.txt`, `required.txt`, `deprecated.txt`.

```python
current_file = "routes.txt"
required_file = "required.txt"
deprecated_file = "deprecated.txt"
report_file = "release_report.txt"

# TODO: Define compile_release(current, required, deprecated).
# TODO: Read input files, normalize nonempty lines, call function.
# TODO: Use all()/any() checks; write and print report.
```

## Requirements

1. Read `routes.txt`, `required.txt`, and `deprecated.txt`; each nonempty line is a route.
2. Define `compile_release(current, required, deprecated)` returning the relevant computed data rather than printing inside it.
3. Count original routes (including duplicates), unique deployed routes, required routes missing, and currently deployed deprecated routes.
4. Build final routes by removing deprecated routes and adding required routes; return them in a **sorted List**.
5. Use `all()` to verify every required route is in the final list, and `any()` to check whether any deprecated route remains.
6. Write `release_report.txt` in this folder and print the same computed report to the terminal.
7. The three source `.txt` files must be left completely unchanged.

## Expected Output for the Provided Input

```text
Original Routes: 5
Unique Routes: 4
Missing: ['/health']
Deprecated Deployed: ['/legacy']
Final Routes: ['/health', '/pay', '/refund', '/status']
Required Present: True
Deprecated Absent: True
```

## Constraints

- Run from this folder to ensure relative file paths work.
- Only create/overwrite `release_report.txt`, never the three input files.
- Do not require `map`, `filter`, exception handling, or database libraries.

## Test Cases & Edge Cases

- Add another `/pay` line to `routes.txt`; the original count changes but the unique count does not.
- Remove `/status` from `routes.txt` and verify it is reported missing and then added back.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
