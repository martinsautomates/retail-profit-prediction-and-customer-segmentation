"""Create fictional retail rows without reading any external dataset."""

import csv
from datetime import date, timedelta
from pathlib import Path
from random import Random

PRODUCTS = {
    "Technology": [("Demo Dock", "Accessories", 89), ("Demo Monitor", "Displays", 380)],
    "Furniture": [("Demo Desk", "Tables", 250), ("Demo Chair", "Chairs", 130)],
    "Office Supplies": [("Demo Binder", "Binders", 12), ("Demo Paper Pack", "Paper", 8)],
}
REGIONS = [
    ("US", "West", "United States", "Demo West"),
    ("EU", "Central", "Germany", "Demo Central"),
    ("APAC", "Oceania", "Australia", "Demo Oceania"),
]
FIELDS = [
    "order_id", "order_date", "ship_date", "ship_mode", "customer_name", "segment",
    "state", "country", "market", "region", "product_id", "category", "sub_category",
    "product_name", "sales", "quantity", "discount", "profit", "shipping_cost",
    "order_priority", "year",
]


def generate_rows():
    rng = Random(42)
    rows = []
    margins = {"Technology": 0.33, "Furniture": 0.24, "Office Supplies": 0.42}
    for order_number in range(1, 1601):
        year = 2011 + (order_number - 1) // 400
        order_date = date(year, 1, 1) + timedelta(days=rng.randrange(365))
        ship_date = order_date + timedelta(days=rng.randrange(1, 7))
        customer = rng.randrange(1, 101)
        market, region, country, state = REGIONS[customer % len(REGIONS)]
        segment = ["Consumer", "Corporate", "Home Office"][customer % 3]

        for line_number in range(rng.randrange(1, 4)):
            category = rng.choice(list(PRODUCTS))
            product, sub_category, price = rng.choice(PRODUCTS[category])
            quantity = rng.randint(1, 8)
            discount = rng.choice([0, 0, 0.05, 0.10, 0.20, 0.30, 0.40, 0.60, 0.70])
            price_before_discount = round(price * rng.uniform(0.83, 1.17) * quantity, 2)
            sales = round(price_before_discount * (1 - discount), 2)
            shipping = round(rng.uniform(2, 14) * quantity, 2)
            profit = round(
                sales - price_before_discount * (1 - margins[category]) - shipping
                + rng.uniform(-12, 12),
                2,
            )
            date_format = "%d/%m/%Y" if order_number % 2 else "%d-%m-%Y"
            rows.append({
                "order_id": f"DEMO-{year}-{order_number:04d}",
                "order_date": order_date.strftime(date_format),
                "ship_date": ship_date.strftime(date_format),
                "ship_mode": "Standard Class",
                "customer_name": "" if line_number == 0 and order_number % 47 == 0 else f"Demo Customer {customer:03d}",
                "segment": segment,
                "state": state,
                "country": country,
                "market": market,
                "region": region,
                "product_id": f"DEMO-{sub_category.upper()}",
                "category": f" {category} " if order_number % 79 == 0 else category,
                "sub_category": sub_category,
                "product_name": product,
                "sales": f"{sales:,.2f}",
                "quantity": quantity,
                "discount": discount,
                "profit": "" if line_number == 0 and order_number % 113 == 0 else profit,
                "shipping_cost": shipping,
                "order_priority": "Medium",
                "year": year,
            })
    return rows + [rows[index].copy() for index in range(0, len(rows), 493)]


if __name__ == "__main__":
    destination = Path(__file__).resolve().parent / "data" / "Synthetic_Retail_Sales.csv"
    destination.parent.mkdir(exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(generate_rows())
    print(f"Created {destination.name}")
