# Problem 05 — Lambda Billing Checks

**Day:** 06 · **Difficulty:** Hard · **Topics:** lambda, `all()`, `any()`, `sum()`, `round()`, `bin()`, `range()`  
**Status:** Not solved

## Problem Description

Compute a compact receipt for several line items and apply a per-line discount. Use the new built-ins instead of manually accumulating every total.

## Given

The starter file includes the exact given data.

```python
prices = [149.50, 199.00, 50.00]
discounts = [10, 0, 20]
receipt_code = 13

# TODO: Define a lambda for discount price.
# TODO: Generate discounted line totals using a loop and round().
# TODO: Calculate all()/any()/sum()/bin() report.
```

## Requirements

1. Define a **one-expression** lambda that calculates a line's price after its percentage discount.
2. Use a loop over the matching price/discount positions (you may use `range(len(...))`).
3. Create a List of line totals rounded to two decimal places using `round()`.
4. Calculate the grand total with `sum()` and print it with two decimal places.
5. Use `all()` to check prices are strictly positive and `any()` to test whether any discount exceeds `15`.
6. Convert the supplied receipt code to binary with `bin()`.
7. Do not edit the original price and discount lists.

## Expected Output for the Provided Input

```text
Discounted Lines: [134.55, 199.0, 40.0]
Total: 373.55
All Prices Positive: True
Any Discount Above 15%: True
Receipt Code Binary: 0b1101
```

## Constraints

- Use `lambda`, not a named `def`, for the discount calculation.
- No `map()` or `filter()` (these lessons follow video 70).

## Test Cases & Edge Cases

- Change one price to zero and recheck `all()`.
- Change the final discount from 20% to exactly 15% and recheck the strict comparison.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
