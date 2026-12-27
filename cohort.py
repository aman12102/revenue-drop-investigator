"""Cohort retention with Pandas and Seaborn. Run: python cohort.py"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from analysis import load


def retention(df: pd.DataFrame) -> pd.DataFrame:
    a = df.assign(month_no=(df.order_date.dt.year - 2024) * 12 + df.order_date.dt.month - 1)
    a = a[["customer_id", "month_no"]].drop_duplicates()
    a["cohort_no"] = a.groupby("customer_id").month_no.transform("min")
    a["months_after"] = a.month_no - a.cohort_no
    counts = a.groupby(["cohort_no", "months_after"]).size().unstack()
    return (100 * counts.div(counts[0], axis=0)).round(1)


def main():
    table = retention(load())
    table.to_csv("outputs/cohort_retention.csv")
    view = table.loc[:11, 1:12]
    view.index = pd.period_range("2024-01", periods=len(view), freq="M").astype(str)
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(view, annot=True, fmt=".0f", cmap="Blues", ax=ax, cbar_kws={"label": "% still buying"})
    ax.set_xlabel("Months after first order in the data")
    ax.set_ylabel("Cohort")
    fig.tight_layout()
    fig.savefig("images/cohort_retention.png", dpi=120)
    print(view.mean().round(1).to_string())


if __name__ == "__main__":
    main()
