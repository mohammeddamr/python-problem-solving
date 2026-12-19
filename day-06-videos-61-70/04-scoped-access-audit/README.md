# Problem 04 — Scoped Access Audit

**Day:** 06 · **Difficulty:** Challenging · **Topics:** `global` vs local scope, `*args`, `**kwargs`, loops, dict/set policy  
**Status:** Not solved

## Problem Description

Build an authorization function that returns a decision, while incrementing a global audit counter exactly once per call. The requested route list and the policy flags vary between calls.

## Given

The starter file includes the exact given data.

```python
users = {
    "mona": {"active": True, "routes": {"/pay", "/refund"}},
    "omar": {"active": False, "routes": {"/pay"}},
    "sara": {"active": True, "routes": {"/status"}}
}
checks = [
    ("mona", ("/pay", "/refund"), {"require_active": True}),
    ("omar", ("/pay",), {"require_active": True}),
    ("sara", ("/status",), {}),
    ("mona", ("/pay", "/admin"), {"require_active": False}),
]
audit_checks = 0

# TODO: Define check_access(username, *requested_routes, **flags).
# TODO: Increment global audit_checks once per call.
# TODO: Print dynamic decisions and the final counter.
```

## Requirements

1. Define a global `audit_checks` counter initially `0`.
2. Define `check_access(username, *requested_routes, **flags)` returning a Boolean.
3. Increment the global `audit_checks` **once per function invocation**, even when access is denied.
4. If the user does not exist, deny. If `require_active` is absent it defaults to `True`.
5. Deny if active is required but the account is inactive; deny if any requested route is not allowed for the user.
6. Call this function for all supplied checks using positional and keyword argument unpacking.
7. Print ALLOWED/DENIED for each check and then the audit count.

## Expected Output for the Provided Input

```text
mona: ALLOWED
omar: DENIED
sara: ALLOWED
mona: DENIED
Audit Checks: 4
```

## Constraints

- Do not change the input users and checks.
- This exercise intentionally tests the `global` keyword; do not hide the counter inside a class or external library.

## Test Cases & Edge Cases

- Call the function on an unknown user and confirm that the audit count still increases.
- Try `require_active=False` for `omar` and see how the decision changes.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
