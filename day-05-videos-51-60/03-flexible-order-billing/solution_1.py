"""Flexible Order Billing — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""
# ## Problem Description
# Write one reusable billing function that accepts any number of order lines and configurable discounts/shipping. An order line is a `(quantity, unit_price)` tuple.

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
#sol:
def invoice(*line_items,discount_pct=0,shipping=0): ## input is ((quantity,price) one or more ), dsct in percent with default0, shipping default 0
    subtotal,order_total=0,0
    for item_qty,item_price in line_items:
        subtotal+=item_qty*item_price
    discount=subtotal*discount_pct/100
    order_total=subtotal-discount+shipping
    return subtotal,order_total

grand_total=0
for order_id in orders:
    subtotal,ordertotal=invoice(*orders[order_id],**pricing[order_id])
    grand_total+=ordertotal
    print(f"""{order_id} | subtotal={subtotal:,.2f} | order_total={ordertotal:,.2f}""")
print(f"Grand total:{grand_total:,.2f}",)
# ## Requirements

# 1. Define `invoice(*line_items, discount_pct=0, shipping=0)` and return both subtotal and final amount.
# 2. Each line item contributes `quantity * unit_price` to the subtotal.
# 3. Apply discount to subtotal first, then add shipping (do not discount shipping).
# 4. Call the function for each order using `*` to unpack its line items, and `**` to unpack its pricing configuration.
# 5. Print per-order subtotal/final with **exactly two decimal places** and a grand total.
# 6. Use parameters for all changing prices and quantities; never manually type the output totals.

# ## Expected Output for the Provided Input

# ```text
# ORD-101 | subtotal=330.00 | total=322.00
# ORD-102 | subtotal=270.00 | total=270.00
# ORD-103 | subtotal=500.00 | total=475.00
# Grand Total: 1067.00
# ```