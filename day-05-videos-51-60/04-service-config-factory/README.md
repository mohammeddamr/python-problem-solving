# Problem 04 — Service Config Factory

**Day:** 05 · **Difficulty:** Hard · **Topics:** `**kwargs`, unpacking dictionaries, default configuration, `.update()`, functions  
**Status:** Not solved

## Problem Description

Three services receive optional configuration overrides. Write a configuration factory that starts from defaults and applies the supplied keyword options, while protecting the original defaults.

## Given

The starter file includes the exact given data.

```python
defaults = {"timeout": 30, "retries": 2, "region": "eu"}
profiles = [
    {"name": "payments", "options": {"timeout": 45, "region": "me"}},
    {"name": "search", "options": {"retries": 0}},
    {"name": "auth", "options": {"timeout": 10, "retries": 3, "region": "us"}},
]

# TODO: Define build_config(name, **options) with a new result each call.
# TODO: Use dictionary unpacking for each profile call.
# TODO: Print report; do not edit `defaults`.
```

## Requirements

1. Define `build_config(name, **options)` returning a new dictionary containing `service`, `timeout`, `retries`, and `region`.
2. Default values are `timeout=30`, `retries=2`, and `region="eu"`.
3. Apply supplied options to the result, not the shared `defaults` dictionary.
4. Call the factory using `**profile["options"]` for each profile.
5. Print service configurations in the original profile order; then print the unchanged `defaults`.
6. If an additional option such as `trace=True` is provided, preserve it in the returned dictionary without changing the factory definition.

## Expected Output for the Provided Input

```text
payments | timeout=45 | retries=2 | region=me
search | timeout=30 | retries=0 | region=eu
auth | timeout=10 | retries=3 | region=us
Original Defaults: {'timeout': 30, 'retries': 2, 'region': 'eu'}
```

## Constraints

- No `copy.deepcopy()` or mutable default arguments.
- Do not hardcode service output values.

## Test Cases & Edge Cases

- Add a `trace=True` option to one profile and verify it exists in the returned configuration.
- Change `defaults["timeout"]` to `50`, then verify the factory uses the new default.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
