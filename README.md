# Revenue Drop Investigator
**Question:** revenue fell 15.7% from 2024 to 2025. Why, and what should be done?

![Revenue bridge](images/revenue_bridge.png)

## Skills shown
| Skill | Where |
|---|---|
| MySQL 8: ETL, data reconciliation, CTEs, window functions | `sql/mysql/` |
| Cohort analysis | `cohort.py`, `sql/mysql/02_cohort.sql` |
| Root-cause and variance analysis | `analysis.py` |
| Pandas, Seaborn, Matplotlib | `cohort.py`, `chart.py` |
| Streamlit dashboard | `app.py` |

## Cohort retention
About 14-15% of a cohort buys again in any given later month (simulated data). The MySQL query and
`cohort.py` were run and agree. Cohorts are based on the first order in this data.

![Cohort retention](images/cohort_retention.png)

## Answer (synthetic data)
| Effect | INR crore | Meaning |
|---|---|---|
| Volume | -1.06 | Change in total units sold |
| Mix | -0.53 | Change in which products sold |
| Price | -0.28 | Change in average selling price |
| **Total** | **-1.87** | |

- By region: West -38.6%, North -5.8%, South -4.7%, East -5.8%
- Largest product declines: Laptop 14in -18.0%, Laptop 15in Pro -20.9%, Smartphone A -15.0%

## Recommended next steps
1. Find out why West orders fell: stock, sales coverage or competitors
2. Review laptop demand and availability
3. Test whether the smartphone price cut brought enough extra units to pay for itself

## Run
    pip install -r requirements.txt
    streamlit run app.py
    python -m pytest

## Method
For each product: volume = change in total units x previous average price; mix = change in product
share x previous price; price = change in average price x current units. The three add up to the change.

## Data and limitations
- **Synthetic** data (seed 21): 13,229 order lines and 2,868 customers, built to behave like a retailer:
  festive-season peaks, weekend demand, repeat buyers, business bulk orders and discounts
- Planted causes that build up during 2025: fewer West orders, weaker laptop demand and a 10% smartphone
  price cut from March. The tests check that the analysis finds the West and laptop declines
- The findings show the method and say nothing about a real business
- Effects depend on the current filter and on measuring mix at product level
- Revenue only: no costs, returns or cancellations
