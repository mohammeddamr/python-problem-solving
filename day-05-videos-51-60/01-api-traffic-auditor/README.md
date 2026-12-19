# Problem 01 — API Traffic Auditor

**Day:** 05 · **Difficulty:** Hard · **Topics:** `for`, nested loops, `for...else`, `break`, functions, dictionaries, sets  
**Status:** Not solved

## Problem Description

An API gateway recorded request events. Build a reusable function to summarize traffic for only the supported services. Unknown service names should be ignored, but counted. You must not modify the input records.

## Given

The starter file includes the exact given data.

```python
supported_services = ["auth", "payments", "search"]
events = [
    {"service": "auth", "status": 200, "ip": "10.0.0.1"},
    {"service": "payments", "status": 503, "ip": "10.0.0.2"},
    {"service": "auth", "status": 401, "ip": "10.0.0.3"},
    {"service": "search", "status": 200, "ip": "10.0.0.2"},
    {"service": "payments", "status": 200, "ip": "10.0.0.4"},
    {"service": "auth", "status": 429, "ip": "10.0.0.3"},
    {"service": "search", "status": 503, "ip": "10.0.0.5"},
    {"service": "payments", "status": 503, "ip": "10.0.0.2"},
    {"service": "legacy", "status": 503, "ip": "10.0.0.9"},
]

# TODO: Define analyze_traffic(events, supported_services).
# TODO: Compute a reusable result using nested loops and for...else.
# TODO: Print a dynamic summary; do not hardcode the expected output.
```

## Requirements

1. Define `analyze_traffic(events, supported_services)` that **returns** the summary data; printing must happen outside the function.
2. For each recognized service, count **all** its requests and those with status `>= 400`.
3. Track unique IP addresses that generated failed requests in recognized services.
4. Count events with an unsupported service separately as `Ignored`.
5. Use a nested loop and a meaningful `for...else` (the `else` should run only when no supported service matched). Use `break` when the matching service is found.
6. Display supported service results in the order listed in `supported_services`, then totals and sorted failed IPs.
7. Keep the original `events` and `supported_services` unchanged.

## Expected Output for the Provided Input

```text
auth | requests=3 | failed=2
payments | requests=3 | failed=2
search | requests=2 | failed=1
Processed: 8
Failed: 5
Ignored: 1
Failed IPs: ['10.0.0.2', '10.0.0.3', '10.0.0.5']
```

## Constraints

- Do not use `all()`, `any()`, `map()`, `filter()`, or external libraries.
- Use at least one nested `for` and `for...else` intentionally.

## Test Cases & Edge Cases

- Add a second unknown service and confirm only `Ignored` changes.
- Add a successful event to `auth` and verify its total rises but failed count does not.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
