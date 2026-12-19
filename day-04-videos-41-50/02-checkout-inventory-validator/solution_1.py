"""Checkout & Inventory Validator | Day 04 | Videos 41–50.
Independent solution: see README.md. No finished solution included.
"""

# TODO: Validate each cart line in a while loop.
# TODO: Update remaining stock only for accepted lines.
# TODO: Apply tiered coupon and shipping conditions.
# TODO: Compute and print the invoice and stock report.


# ## Requirements

# 1. Iterate over `cart` using `while` (do not use `for`).
# 2. For each line apply **priority**: unknown product → `UNKNOWN_PRODUCT`; non-positive quantity → `INVALID_QTY`; quantity exceeds **current remaining stock** → `OUT_OF_STOCK`; otherwise → `ACCEPTED`.
# 3. Display one status per cart line as `Line 1: ACCEPTED` or `Line 4: UNKNOWN_PRODUCT`.
# 4. For an accepted line: add `qty * price` to the subtotal and subtract `qty` from the corresponding product stock.
# 5. Count accepted and rejected lines; do not mutate the `cart` list.
# 6. A coupon provides a discount only when the subtotal is **at least EGP 2,500** and the coupon is valid: `SAVE10` = 10%, `VIP15` = 15%; otherwise 0%. Select the percentage via `if/elif/else`.
# 7. Shipping is free if the **discounted subtotal** is at least EGP 3,000; otherwise add `shipping_fee`.
# 8. Calculate VAT as `14%` of (discounted subtotal + actual shipping), then the final charge.
# 9. Display remaining stock for all three catalog items and print money to exactly 2 decimals.
# 10. Test changing quantities: when a prior line reserves stock, subsequent requests must respect the reduced stock.

# ## Expected Output

# ```text
# Line 1: ACCEPTED
# Line 2: ACCEPTED
# Line 3: OUT_OF_STOCK
# Line 4: UNKNOWN_PRODUCT
# Line 5: INVALID_QTY
# Line 6: ACCEPTED

# Accepted Lines: 3
# Rejected Lines: 3
# Subtotal: EGP 3,530.00
# Discount: EGP 353.00
# Shipping: EGP 0.00
# VAT: EGP 444.78
# Final Charge: EGP 3,621.78
# Stock Left: keyboard=0, mouse=6, headset=2
# ```


catalog = {
    "keyboard": {"price": 850.0, "stock": 3},
    "mouse": {"price": 245.0, "stock": 10},
    "headset": {"price": 1190.0, "stock": 2}
}
cart = [
    {"product": "keyboard", "qty": 2},
    {"product": "mouse", "qty": 4},
    {"product": "headset", "qty": 3},
    {"product": "usb-cable", "qty": 1},
    {"product": "mouse", "qty": 0},
    {"product": "keyboard", "qty": 1}
]
coupon = "SAVE10"
valid_coupons = {"SAVE10", "VIP15"}
shipping_fee = 65
vat_pct = 14

#sol
accepted_count=0
denied_count=0
i=0
subtotal=0
while(i<len(cart)):
    cart_product=cart[i]
    if cart_product["product"] in catalog:
        catalog_product=catalog[cart_product["product"]]
        if cart_product["qty"] >0 :
            if cart_product["qty"] <= catalog_product["stock"]:
                result="ACCEPTED"
                catalog_product["stock"]-=cart_product["qty"]
                subtotal+=(cart_product["qty"]*catalog_product["price"])
            else:
                result="OUT_OF_STOCK"
        else:
            result="INVALID_QTY"
    else:
        result="UNKNOWN_PRODUCT"
    
    if result=="ACCEPTED":
        accepted_count+=1
    else:
        denied_count+=1
    print(f"""Line {i+1}: {result}""")
    i+=1

if subtotal>=2500 and (coupon in valid_coupons):
    if coupon== "SAVE10" :
        discount_percent=10
    elif coupon== "VIP15":
        discount_percent=15
    else:
        discount_percent=0 #not needed but required in the problem requirments
else:
    discount_percent=0
discount=subtotal*discount_percent/100

shipping= 0 if (subtotal-discount)>=3000 else shipping_fee
vat=(shipping+subtotal-discount)*vat_pct/100
final_price=subtotal+shipping-discount+vat

print(f""" 
# Accepted Lines: {accepted_count}
# Rejected Lines: {denied_count}
# Subtotal: EGP {subtotal:,.2f}
# Discount: EGP {discount:,.2f}
# Shipping: EGP {shipping:,.2f}
# VAT: EGP {vat:,.2f}
# Final Charge: EGP {final_price:,.2f}
# Stock Left: keyboard={catalog["keyboard"]["stock"]}, mouse={catalog["mouse"]["stock"]}, headset={catalog["headset"]["stock"]}
""")