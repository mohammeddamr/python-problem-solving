# Problem 03 — Flexible Order Billing

**Day:** 05 · **Difficulty:** Challenging · **Topics:** `return`, `*args`, default parameters, `**` keyword unpacking, loops, numeric formatting  
**Status:** Not solved

## Problem Description

Write one reusable billing function that accepts any number of order lines and configurable discounts/shipping. An order line is a `(quantity, unit_price)` tuple.

## Given

The starter file includes the exact given data.

```python
orders = {
    "ORD-101": [(2, 125.0), (1, 80.0)],
    "ORD-102": [(3, 60.0), (2, 45.0)],
    "ORD-103": [(1, 500.0)]
}
pricing = {
    "ORD-101": {"discount_pct": 10, "shipping": 25},
    "ORD-102": {},
    "ORD-103": {"discount_pct": 15, "shipping": 50},
}

# TODO: Define invoice(*line_items, discount_pct=0, shipping=0).
# TODO: Use * and ** when calling it.
# TODO: Display the summary using returned values.
```

## Requirements

1. Define `invoice(*line_items, discount_pct=0, shipping=0)` and return both subtotal and final amount.
2. Each line item contributes `quantity * unit_price` to the subtotal.
3. Apply discount to subtotal first, then add shipping (do not discount shipping).
4. Call the function for each order using `*` to unpack its line items, and `**` to unpack its pricing configuration.
5. Print per-order subtotal/final with **exactly two decimal places** and a grand total.
6. Use parameters for all changing prices and quantities; never manually type the output totals.

## Expected Output for the Provided Input

```text
ORD-101 | subtotal=330.00 | total=322.00
ORD-102 | subtotal=270.00 | total=270.00
ORD-103 | subtotal=500.00 | total=475.00
Grand Total: 1067.00
```

## Constraints

- Do not use `sum()` (covered in video 70).
- No external pricing packages or completed solution snippets.

## Test Cases & Edge Cases

- Add a new order with three product lines and no pricing overrides.
- Change `discount_pct` for `ORD-101` to `0` without modifying the billing function.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
