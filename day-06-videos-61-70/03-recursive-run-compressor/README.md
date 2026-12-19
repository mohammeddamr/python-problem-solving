# Problem 03 — Recursive Run Compressor

**Day:** 06 · **Difficulty:** Challenging · **Topics:** recursion, base cases, string slicing, functions, case-sensitivity  
**Status:** Not solved

## Problem Description

Some upstream systems produce strings with long runs of duplicated adjacent characters. Remove duplicates **only when consecutive** while preserving capitalization.

## Given

The starter file includes the exact given data.

```python
samples = ("aaabbccccd", "xxxyzzzz", "ABBA", "")

# TODO: Define recursive compress_runs(text).
# TODO: Print each sample and its dynamically computed result.
```

## Requirements

1. Define `compress_runs(text)` and implement its core transformation recursively.
2. When consecutive characters are equal, keep only one; nonconsecutive repeats should remain.
3. Provide a correct base case for an empty string and a one-character string.
4. Use slicing and string concatenation; do not use `.replace()` with a list of known patterns.
5. Print a result for each supplied sample and add one test for an empty input.
6. No `for` or `while` loop **inside** `compress_runs` (a loop for running test samples is allowed).

## Expected Output for the Provided Input

```text
'aaabbccccd' -> 'abcd'
'xxxyzzzz' -> 'xyz'
'ABBA' -> 'ABA'
'' -> ''
```

## Constraints

- Do not use regular expressions, groupby, or imported libraries.
- Use a terminating recursion/base case.

## Test Cases & Edge Cases

- Test `compress_runs("aaaaa")`.
- Test `compress_runs("AaA")` to confirm case-sensitivity.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
