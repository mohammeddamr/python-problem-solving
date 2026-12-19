# Problem 07 — Predict the Output — File Cursor, Recursion & Built-ins

**Day:** 06 · **Difficulty:** Bonus · Challenging · **Topics:** file cursor `read`/`seek`/`tell`, recursion, lambda, `all()`, `any()`, `sum()`  
**Status:** Not solved

## Problem Description

This is a code tracing problem. The provided `cursor.txt` is used for a short, deterministic reading sequence. Before running, predict all printed lines and explain why the file pointer changes.

## Given

The starter file includes the exact given data. Also provided: `cursor.txt`.

```python
f = open("cursor.txt", "r")
first = f.read(2)
position = f.tell()
f.seek(0)
line = f.readline().strip()
piece = f.read(2)
f.close()

def compress(text):
    if len(text) <= 1:
        return text
    if text[0] == text[1]:
        return compress(text[1:])
    return text[0] + compress(text[1:])

normalize = lambda value: value.strip().lower()

print(first, position)
print(line)
print(piece)
print(compress("aaabbcc"))
print(normalize(" API "))
print(all([True, 1, "x"]))
print(any([0, "", 5]))
print(sum([3, 4], 10))
```

## Requirements

1. Predict all 8 printed lines in order, without executing first.
2. Trace how `.read()`, `.tell()`, `.seek()` and `.readline()` affect the file cursor.
3. Trace the recursive compression function and its base cases.
4. Explain why `all()` and `any()` return different Booleans on the provided input.
5. Write predictions in the README, then execute from this problem folder to check.

## Prediction Task (do not read an answer)

```text
[Predict 8 printed lines before executing. The starter deliberately does not include the answers.]
```

## Constraints

- Do not change `cursor.txt` before the first prediction.
- Run from this problem folder, where the fixture is stored.

## Test Cases & Edge Cases

- Explain what happens if the `seek(0)` call is removed.
- Change the first `.read(2)` to `.read(4)` and predict the new cursor position.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
