"""Dashboard. Run: streamlit run app.py"""
import altair as alt
import pandas as pd
import streamlit as st

from analysis import bridge, drivers, load, summary
from make_data import make_data

st.set_page_config(page_title="Revenue Drop Investigator", layout="wide")


@st.cache_data
def data():
    df = make_data()
    df["order_date"] = pd.to_datetime(df.order_date)
    df["year"] = df.order_date.dt.year
    df["revenue"] = df.quantity * df.unit_price
    return df


st.title("Why did revenue drop?")
st.caption("2025 vs 2024. Synthetic data, not a real business.")
df = data()
regions = st.sidebar.multiselect("Region", sorted(df.region.unique()))
products = st.sidebar.multiselect("Product", sorted(df["product"].unique()))
if regions:
    df = df[df.region.isin(regions)]
if products:
    df = df[df["product"].isin(products)]

b = bridge(df)
change = b["revenue_after"] - b["revenue_before"]
a, c, d = st.columns(3)
a.metric("Revenue 2024 (INR crore)", f"{b['revenue_before'] / 1e7:,.2f}")
c.metric("Revenue 2025 (INR crore)", f"{b['revenue_after'] / 1e7:,.2f}", f"{change / b['revenue_before']:+.1%}")
d.metric("Change (INR crore)", f"{change / 1e7:+,.2f}")

st.subheader("What caused the change (INR crore)")
steps = pd.DataFrame({"effect": ["Volume", "Mix", "Price"],
                      "crore": [b["volume"] / 1e7, b["mix"] / 1e7, b["price"] / 1e7]})
st.altair_chart(alt.Chart(steps).mark_bar().encode(
    x=alt.X("effect", sort=None, title=None), y=alt.Y("crore", title=None),
    color=alt.condition(alt.datum.crore < 0, alt.value("#d62728"), alt.value("#2ca02c"))),
    width='stretch')

left, right = st.columns(2)
for box, column in ((left, "region"), (right, "product")):
    box.subheader(f"Change by {column}")
    box.dataframe(drivers(df, column).style.format("{:,.1f}"))

st.subheader("Customers driving the decline")
st.dataframe(drivers(df, "customer_id").head(10)[["before", "after", "change"]].style.format("{:,.0f}"))
st.subheader("Summary")
st.text(summary(df))
