import random, csv
from datetime import date, timedelta

random.seed(42)
branches = ["Cairo", "Giza", "Alexandria", "Mansoura", "Tanta"]
categories = {
    "Dairy": (20, 120), "Bakery": (10, 80), "Beverages": (15, 150),
    "Snacks": (10, 100), "Cleaning": (30, 250), "Fruits & Vegetables": (15, 200),
}
payments = ["Cash", "Card", "Mobile Wallet"]
customer_types = ["Member", "Non-Member"]

rows = []
start = date(2026, 1, 1)
for i in range(1, 801):
    cat = random.choice(list(categories))
    lo, hi = categories[cat]
    unit_price = random.randint(lo, hi)
    qty = random.randint(1, 10)
    rating = random.choice([3, 4, 4, 5, 5, 2, 1])
    rows.append({
        "OrderID": 1000 + i,
        "Date": (start + timedelta(days=random.randint(0, 340))).isoformat(),
        "Branch": random.choice(branches),
        "Category": cat,
        "CustomerType": random.choice(customer_types),
        "Payment": random.choice(payments),
        "UnitPrice": unit_price,
        "Quantity": qty,
        "Sales": unit_price * qty,
        "Rating": rating,
    })

rows.sort(key=lambda r: r["Date"])
with open("supermarket_sales.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
print("rows:", len(rows))
