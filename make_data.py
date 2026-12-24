"""Synthetic order lines for 2024 and 2025 with three planted causes of a revenue drop."""
import numpy as np
import pandas as pd

PRODUCTS = {"Laptop": 55000, "Phone": 20000, "Headphones": 2500, "Desk": 8000, "Chair": 4500, "Notebook": 60}
REGIONS = ["North", "South", "East", "West"]


def make_data(seed: int = 21) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    frames = []
    for year in (2024, 2025):
        for region in REGIONS:
            for product, price in PRODUCTS.items():
                n = 250
                if year == 2025 and region == "West":
                    n = 160                      # cause 1: West sells less
                if year == 2025 and product == "Laptop":
                    n = int(n * 0.85)            # cause 2: shift away from the priciest product
                unit = price * (0.90 if year == 2025 and product == "Phone" else 1.0)  # cause 3: price cut
                days = pd.to_datetime(f"{year}-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
                frames.append(pd.DataFrame({
                    "order_date": days.strftime("%Y-%m-%d"), "region": region, "product": product,
                    "customer_id": rng.integers(1, 3001, n), "quantity": rng.integers(1, 5, n),
                    "unit_price": (unit * rng.normal(1, 0.02, n)).round(2)}))
    df = pd.concat(frames, ignore_index=True)
    df.insert(0, "order_id", np.arange(1, len(df) + 1))
    return df


if __name__ == "__main__":
    make_data().to_csv("sales.csv", index=False)
