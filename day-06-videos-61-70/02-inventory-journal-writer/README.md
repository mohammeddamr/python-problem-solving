# Problem 02 — Inventory Journal Writer

**Day:** 06 · **Difficulty:** Hard · **Topics:** file `.read()`, `.readline()`, `.writelines()`, append, `seek(0)`  
**Status:** Not solved

## Problem Description

An inventory export contains product quantities. Read it, identify low-stock items, and write a new human-readable report without modifying the source file.

## Given

The starter file includes the exact given data. Also provided: `inventory.txt`.

```python
input_filename = "inventory.txt"
output_filename = "inventory_report.txt"
low_stock_threshold = 6

# TODO: Read each item and count low-stock products.
# TODO: Write report header and item lines, then append a summary.
# TODO: Reopen, seek(0), and inspect its first line.
```

## Requirements

1. Read `inventory.txt`: each nonempty row is `product,quantity`.
2. Collect all items where quantity is **strictly less than** `6`.
3. Generate `inventory_report.txt` using write mode, including a header and one line per original item.
4. Append a final summary line using append mode, without overwriting the earlier report.
5. Reopen the generated report, call `seek(0)` and read its first line; show that line in the console.
6. Print the number of items and a sorted List of low-stock product names.
7. Do not change `inventory.txt` or create files outside the current problem folder.

## Expected Output for the Provided Input

```text
Items: 3
Low Stock: ['mouse']
Report First Line: INVENTORY REPORT
```

## Constraints

- Run from this problem folder because file paths are relative.
- Output file may be overwritten on each run; the input fixture must never be overwritten.

## Test Cases & Edge Cases

- Change mouse stock to 6; it should no longer be low.
- Add another item to the fixture and verify the report includes it.

## My Approach

<!-- Fill in after solving. Explain WHY your approach works. -->

## My Solution(s)

- [Solution 1](solution_1.py) — first independent approach (not completed yet)
- Optional: add `solution_2.py` for a genuinely different approach and compare them here.

## What I Learned / Mistakes I Corrected

<!-- Record your own mistakes, discoveries, and improvements. -->
