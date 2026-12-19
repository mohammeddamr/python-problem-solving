# Problem 06 — Support Dispatch Batch

**Day:** 05 · **Difficulty:** Challenging · **Topics:** functions, `*args`, keyword-only default, dictionaries, `for`, `continue`, multi-condition logic  
**Status:** Not solved

## Problem Description

Your support backend receives tickets and assigns only eligible, open tickets to an existing support team. The function must be reusable for multiple accepted statuses and priority thresholds.

## Given

The starter file includes the exact given data.

```python
teams = {
    "auth": ("mona",),
    "billing": ("omar", "ali"),
    "infra": ("sara",)
}
tickets = [
    {"id": "T-101", "priority": 1, "team": "auth", "status": "open"},
    {"id": "T-102", "priority": 3, "team": "billing", "status": "open"},
    {"id": "T-103", "priority": 2, "team": "auth", "status": "closed"},
    {"id": "T-104", "priority": 2, "team": "billing", "status": "open"},
    {"id": "T-105", "priority": 1, "team": "infra", "status": "open"},
    {"id": "T-106", "priority": 3, "team": "infra", "status": "open"},
]

# TODO: Define dispatch(tickets, teams, *accepted_statuses, min_priority=2).
# TODO: Return computed assigned entries and skipped count.
# TODO: Call, then print the report.
```

## Requirements

1. Define `dispatch(tickets, teams, *accepted_statuses, min_priority=2)` and return the assigned ticket report plus a skipped count.
2. Ignore a ticket if its status is not accepted, priority is below the threshold, or its team does not exist.
3. For each assigned ticket use the **first agent** in the team's tuple (teams are guaranteed nonempty).
4. Use `continue` meaningfully for excluded tickets.
5. Call `dispatch(tickets, teams, "open", min_priority=2)` and print IDs in original order.
6. Count the assigned and skipped records; the original inputs must stay unchanged.

## Expected Output for the Provided Input

```text
T-102 -> omar
T-104 -> omar
T-106 -> sara
Assigned: 3
Skipped: 3
```

## Constraints

- Do not add a file, network, or database dependency.
- Do not mutate `tickets` or `teams`.

## Test Cases & Edge Cases

- Change `min_priority` to `3` and verify only higher priority tickets remain.
- Add a ticket with an unknown team; it must be counted as skipped.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
