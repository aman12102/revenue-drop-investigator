"""Revenue change = volume effect + mix effect + price effect."""
import pandas as pd


def load(path="sales.csv") -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["order_date"])
    df["year"] = df.order_date.dt.year
    df["revenue"] = df.quantity * df.unit_price
    return df


def bridge(df, before=2024, after=2025) -> dict:
    g = df.groupby(["year", "product"])[["quantity", "revenue"]].sum()
    a, b = g.loc[before], g.loc[after]
    a, b = a.align(b, fill_value=0)
    q0, q1 = a.quantity, b.quantity
    # a product sold in only one year takes its other-year price from the year it exists
    p0 = (a.revenue / q0.where(q0 > 0)).fillna(b.revenue / q1.where(q1 > 0))
    p1 = (b.revenue / q1.where(q1 > 0)).fillna(p0)
    total0, total1 = q0.sum(), q1.sum()
    average0 = (q0 * p0).sum() / total0
    return {"revenue_before": float(a.revenue.sum()),
            "volume": float((total1 - total0) * average0),
            "mix": float(total1 * ((q1 / total1 - q0 / total0) * p0).sum()),
            "price": float((q1 * (p1 - p0)).sum()),
            "revenue_after": float(b.revenue.sum())}


def drivers(df, column, before=2024, after=2025) -> pd.DataFrame:
    t = df.pivot_table(index=column, columns="year", values="revenue", aggfunc="sum", fill_value=0)
    out = pd.DataFrame({"before": t[before], "after": t[after]})
    out["change"] = out.after - out.before
    out["change_pct"] = 100 * out.change / out.before.where(out.before != 0)
    return out.sort_values("change")


def summary(df) -> str:
    b = bridge(df)
    change = b["revenue_after"] - b["revenue_before"]
    region, product = drivers(df, "region"), drivers(df, "product")
    effects = sorted(["volume", "mix", "price"], key=lambda k: b[k])
    return "\n".join([
        f"Revenue changed by {change / b['revenue_before']:+.1%} (INR {change / 1e7:+.2f} crore), 2025 vs 2024.",
        "Effects: " + ", ".join(f"{k} INR {b[k] / 1e7:+.2f} crore" for k in effects) + ".",
        f"Largest regional change: {region.index[0]} ({region.change_pct.iloc[0]:+.1f}%).",
        f"Largest product change: {product.index[0]} ({product.change_pct.iloc[0]:+.1f}%)."])
