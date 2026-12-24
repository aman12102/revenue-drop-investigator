"""Synthetic but business-like order lines for an Indian electronics and office retailer, 2024-2025."""
import numpy as np
import pandas as pd

# product: (category, list price in INR, relative popularity, usual max quantity)
PRODUCTS = {
    "Laptop 14in": ("Electronics", 52990, 7, 2), "Laptop 15in Pro": ("Electronics", 74990, 3, 2),
    "Smartphone A": ("Electronics", 14999, 12, 2), "Smartphone Pro": ("Electronics", 32999, 5, 2),
    "Headphones": ("Accessories", 2499, 14, 3), "Keyboard": ("Accessories", 1299, 9, 4),
    "Office Desk": ("Furniture", 8499, 5, 3), "Office Chair": ("Furniture", 5299, 8, 4),
    "Notebook Pack": ("Stationery", 349, 10, 10), "Printer Paper": ("Stationery", 299, 11, 12)}
CITIES = {"North": ["Delhi", "Jaipur", "Lucknow"], "South": ["Bengaluru", "Chennai", "Hyderabad"],
          "East": ["Kolkata", "Patna", "Bhubaneswar"], "West": ["Mumbai", "Pune", "Nagpur"]}
# January to December demand, with a festive peak in October and November
SEASON = [0.90, 0.85, 1.05, 0.90, 0.85, 0.90, 0.95, 1.05, 1.00, 1.35, 1.45, 1.10]


def make_data(seed: int = 21, orders: int = 14000) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    customers = pd.DataFrame({"customer_id": [f"C{i:05d}" for i in range(1, 3501)]})
    customers["region"] = rng.choice(list(CITIES), len(customers), p=[0.27, 0.29, 0.16, 0.28])
    customers["city"] = [rng.choice(CITIES[r]) for r in customers.region]
    customers["segment"] = rng.choice(["Consumer", "Small Business", "Corporate"], len(customers), p=[0.72, 0.20, 0.08])
    # repeat buyers: a few customers order far more often than most
    weight = np.minimum(rng.pareto(1.6, len(customers)) + 0.3, 8.0)
    weight *= np.where(customers.segment == "Corporate", 3.0, 1.0)

    days = pd.date_range("2024-01-01", "2025-12-31")
    day_weight = np.array([SEASON[d.month - 1] * (1.2 if d.weekday() >= 5 else 1.0) for d in days])
    chosen_days = pd.Series(rng.choice(days, orders, p=day_weight / day_weight.sum()))
    who = customers.iloc[rng.choice(len(customers), orders, p=weight / weight.sum())].reset_index(drop=True)
    df = pd.concat([chosen_days.rename("order_date"), who], axis=1).sort_values("order_date", ignore_index=True)

    names = list(PRODUCTS)
    popularity = np.array([PRODUCTS[p][2] for p in names], float)
    df["product"] = rng.choice(names, len(df), p=popularity / popularity.sum())
    df["category"] = df["product"].map(lambda p: PRODUCTS[p][0])
    business = df.segment != "Consumer"
    df["quantity"] = [int(rng.integers(1, PRODUCTS[p][3] + 1)) if b else int(min(rng.geometric(0.75), PRODUCTS[p][3]))
                      for p, b in zip(df["product"], business)]
    festive = df.order_date.dt.month.isin([10, 11])
    df["discount"] = rng.choice([0.0, 0.05, 0.10, 0.15], len(df), p=[0.55, 0.22, 0.16, 0.07])
    df.loc[festive, "discount"] = (df.loc[festive, "discount"] + 0.05).clip(upper=0.20)

    # Planted causes of the 2025 decline; each builds up rather than switching on overnight
    month = (df.order_date.dt.year - 2025) * 12 + df.order_date.dt.month  # 1 = January 2025
    ramp = ((month - 2) / 6).clip(0, 1)
    lost = (df.region == "West") & (rng.random(len(df)) < 0.45 * ramp)                       # 1: West weakens
    lost |= df["product"].str.startswith("Laptop") & (rng.random(len(df)) < 0.22 * ramp)     # 2: laptop demand
    cut = df["product"].str.startswith("Smartphone") & (df.order_date >= "2025-03-01")       # 3: phone price cut
    list_price = df["product"].map(lambda p: PRODUCTS[p][1]) * np.where(cut, 0.90, 1.0)
    df["unit_price"] = (list_price * (1 - df.discount)).round(2)
    df = df[~lost].reset_index(drop=True)
    df["order_date"] = df.order_date.dt.strftime("%Y-%m-%d")
    df.insert(0, "order_id", [f"ORD-{i:06d}" for i in range(100001, 100001 + len(df))])
    return df


if __name__ == "__main__":
    make_data().to_csv("sales.csv", index=False)
