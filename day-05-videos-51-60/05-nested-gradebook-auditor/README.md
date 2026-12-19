# Problem 05 — Nested Gradebook Auditor

**Day:** 05 · **Difficulty:** Challenging · **Topics:** nested dictionary loops, function return, numeric averages, conditions  
**Status:** Not solved

## Problem Description

A training program stores scores by student and subject. Classify each student based on their overall average and the minimum performance in every subject.

## Given

The starter file includes the exact given data.

```python
students = {
    "mona": {"python": [88, 92, 90], "sql": [80, 85]},
    "omar": {"python": [70, 75], "sql": [95, 93, 92]},
    "sara": {"python": [96, 98], "sql": [60, 70]},
}

# TODO: Define evaluate_student(subject_scores).
# TODO: Use nested for loops to aggregate scores.
# TODO: Print status and totals without hardcoding calculations.
```

## Requirements

1. Define `evaluate_student(subject_scores)` returning `(overall_average, ready)`.
2. Compute the overall average across **every individual score**, not as the average of subject averages.
3. A student is `READY` only if overall average is at least `85` and every subject average is at least `75`.
4. Use nested `for` loops over the dictionary and score lists; build counts/totals manually.
5. Print results for all students, their status, and the total number marked `READY`.
6. Keep the original nested dictionary unchanged.

## Expected Output for the Provided Input

```text
mona | average=87.00 | READY
omar | average=85.00 | REVIEW
sara | average=81.00 | REVIEW
Ready: 1
```

## Constraints

- Input guarantees each student has nonempty subjects and score lists.
- Do not require `all()` or `sum()` (videos 69–70).

## Test Cases & Edge Cases

- Try a student who has one low subject but a high overall average.
- Give one student a subject with extra scores and ensure the overall average is weighted correctly.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
