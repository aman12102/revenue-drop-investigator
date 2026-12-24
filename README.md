# Revenue Drop Investigator
**Question:** revenue fell 19.0% from 2024 to 2025. Why, and what should be done?

![Revenue bridge](images/revenue_bridge.png)

## Answer (synthetic data)
| Effect | INR crore | Meaning |
|---|---|---|
| Volume | -2.52 | Fewer units sold |
| Mix | -1.32 | Sales moved away from high-priced products |
| Price | -0.47 | Lower average selling prices |
| **Total** | **-4.30** | |

- West fell 40.3%, against about 12% in each other region
- Laptop lost the most revenue (-21.8%), followed by Phone (-19.7%)

## Recommended next steps
1. Find out why West orders fell: stock, sales coverage or competitors
2. Review laptop demand and availability
3. Check whether the phone price cut brought extra volume; here it did not appear to

## Run
    pip install -r requirements.txt
    streamlit run app.py
    python -m pytest

## Method
For each product: volume = change in total units x previous average price; mix = change in product
share x previous price; price = change in average price x current units. The three add up to the change.

## Data and limitations
- **Synthetic** data, seed 21, about 11,300 order lines. A West decline, fewer laptop orders and a 10%
  phone price cut were planted on purpose; the tests check that the analysis finds the decline
- The findings show the method and say nothing about a real business
- Effects depend on the current filter and on measuring mix at product level
- Customer IDs are random, so the customer table only demonstrates the drill-down
- Revenue only: no costs, returns or cancellations
