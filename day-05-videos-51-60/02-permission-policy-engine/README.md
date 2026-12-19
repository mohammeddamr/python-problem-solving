# Problem 02 — Permission Policy Engine

**Day:** 05 · **Difficulty:** Hard · **Topics:** `for...else`, functions with `*args`, membership, sets, dictionaries  
**Status:** Not solved

## Problem Description

Implement a small role-based authorization engine. Every requested action must be allowed by the account's role. Return a decision without printing inside the authorization function.

## Given

The starter file includes the exact given data.

```python
role_permissions = {
    "viewer": {"read"},
    "editor": {"read", "write"},
    "admin": {"read", "write", "deploy"}
}
requests = [
    {"name": "mona", "role": "admin", "requested": ["read", "deploy"]},
    {"name": "omar", "role": "editor", "requested": ["read", "deploy"]},
    {"name": "sara", "role": "viewer", "requested": ["read"]},
    {"name": "guest", "role": "missing", "requested": ["read"]},
    {"name": "ali", "role": "editor", "requested": ["write", "read"]},
]

# TODO: Define authorize(role, *actions) returning (decision, reason).
# TODO: Iterate over requests; call using *unpacking.
# TODO: Print the report and totals.
```

## Requirements

1. Define `authorize(role, *actions)` that returns both a decision and the **first denied action**, if one exists.
2. If `role` is not in the policy dictionary, the reason is `unknown_role`.
3. If any requested action is not in the role's allowed set, deny immediately, reporting that action.
4. If every action passes, approve. Use a meaningful `for...else` to implement the all-passed case.
5. Use argument unpacking when calling the function with each user's `requested` list.
6. Print one result per user and compute approved/denied totals.
7. Do not mutate roles, requests, or permissions.

## Expected Output for the Provided Input

```text
mona: APPROVED
omar: DENIED deploy
sara: APPROVED
guest: DENIED unknown_role
ali: APPROVED
Approved: 3
Denied: 2
```

## Constraints

- Use `for...else` for the all-approved path.
- No `all()` or `any()`; these are covered later.

## Test Cases & Edge Cases

- Try an empty list of requested actions: decide/document whether the role should be approved.
- Reverse the order of a denied user's requested actions; the first denied action may change.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
