# ============================================================
# Q6. Find Item(s) with Minimum Discount
# Input: item name, price, discount% — find min discount item
# ============================================================

def find_min_discount_items(items):
    discounts = []
    for name, price, pct in items:
        discount = int(price * pct / 100)
        discounts.append((name, discount))

    min_discount = min(d for _, d in discounts)
    result = [name for name, d in discounts if d == min_discount]
    return result

# Test with sample input
items = [
    ("mobile", 10000, 20),
    ("shoe",   5000,  10),
    ("watch",  6000,  15),
    ("laptop", 35000,  5),
]

results = find_min_discount_items(items)
print("Item(s) with minimum discount:")
for r in results:
    print(r)
