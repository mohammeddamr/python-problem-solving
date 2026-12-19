# Problem 01 — Log File Severity Report

**Day:** 06 · **Difficulty:** Hard · **Topics:** file `.readlines()`, nested data parsing, `all()`, `any()`, `sum()`, sets  
**Status:** Not solved

## Problem Description

Read a local application log, summarize severities, and generate a plain-text report file. This problem introduces real file I/O while reusing loop and dictionary skills.

## Given

The starter file includes the exact given data. Also provided: `events.log`.

```python
# Local fixture (do not overwrite): events.log
log_filename = "events.log"
report_filename = "severity_report.txt"

# TODO: Read and parse the log file with open() and readlines().
# TODO: Build boolean checks for all() and any(); count errors with sum().
# TODO: Print and write the generated report into report_filename.
```

## Requirements

1. Open `events.log` in read mode; parse each nonempty line with the format `date|service|severity|message`.
2. Count total entries, `ERROR` entries, and unique service names that produced an error.
3. Build a collection of booleans for each parsed line having exactly 4 nonempty fields; calculate `All Entries Well Formed` using `all()`.
4. Calculate `Has Payment Error` using `any()` over a collection of boolean checks.
5. Calculate `Errors` using `sum()` over your boolean flags or counters.
6. Print the report, then write the same report into `severity_report.txt` using write mode.
7. Close opened files. Do not alter `events.log`.

## Expected Output for the Provided Input

```text
Entries: 6
Errors: 3
Error Services: ['auth', 'payments']
All Entries Well Formed: True
Has Payment Error: True
```

## Constraints

- Run this script with the problem directory as the working directory: `python3 solution_1.py`.
- Do not import `csv`, `json`, `pathlib`, or use `try/except` (covered later).
- Never modify the supplied log fixture.

## Test Cases & Edge Cases

- Change one `ERROR` line to `INFO` and verify your counts change.
- Add a blank line; it should not count as an event.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
