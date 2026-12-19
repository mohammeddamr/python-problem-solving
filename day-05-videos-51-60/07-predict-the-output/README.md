# Problem 07 — Predict the Output — For Loops & Argument Packing

**Day:** 05 · **Difficulty:** Bonus · Challenging · **Topics:** `for...else`, `break`, `*args`, `**kwargs`, references and copies  
**Status:** Not solved

## Problem Description

Predict every printed line **before running this file**. Explain why the `for...else` branch behaves as it does, and distinguish modifying a copied list from modifying its original.

## Given

The starter file includes the exact given data.

```python
records = [2, 4, 7, 8]
copy_records = records.copy()

for value in records:
    if value % 2:
        break
else:
    print("ALL EVEN")

print(value)
copy_records.append(10)
print(records)
print(copy_records[-2:])

def summarize(name, *numbers, active=True, **labels):
    total = 0
    for number in numbers:
        total += number
    return name, total, active, labels.get("region", "global")

settings = {"region": "me"}
result = summarize("api", *records[:2], **settings)
print(result)
print(summarize("db", 5, active=False)[-1])
print(len(settings))
```

## Requirements

1. Predict each printed line in the precise order it appears.
2. Explain how `break` changes `for...else` behavior.
3. Explain which variables share references and which are shallow copies.
4. Explain what `*args` and `**kwargs` collect.
5. Write predictions and reasoning in this README before executing `solution_1.py`.

## Prediction Task (do not read an answer)

```text
[Predict the 6 printed lines before running. Do not include their answers in the starter.]
```

## Constraints

- Do not run until predictions are documented.

## Test Cases & Edge Cases

- Predict first, then execute and compare.
- Change `break` to `continue` and explain how the `for...else` output changes.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
