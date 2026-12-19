"""Flexible Order Billing — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""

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
