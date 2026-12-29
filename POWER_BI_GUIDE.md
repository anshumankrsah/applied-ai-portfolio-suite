# Retail analytics — Power BI practice build

This guide extends the existing, tested retail analytics pipeline. It is a **Power BI-ready practice design and measure specification**, not an executed Power BI report or a published PBIX file. All source records are synthetic.

## Prepare the input

1. Download and extract the existing [Retail Analytics project](retail-data-analytics/Anshuman_Kumar_Retail_Analytics_Project.zip). In the extracted project, run `python -m pip install -r requirements.txt` and `python src/analytics.py`.
2. In Power BI Desktop, use Get data → Text/CSV and load `data/clean_orders.csv` as **Sales**.
3. In Power Query, set `order_date` to Date, IDs/categories/regions to Text, and the paise amounts, `returned` and `quantity` to Whole Number.
4. Confirm one row per order ID. Note that the Python pipeline already isolates invalid rows and exact duplicates.
5. Use the flat Sales table for this exercise; for a star-schema extension, import the customer/product dimensions and create single-direction one-to-many relationships to the corresponding IDs in the fact table.

## DAX measures

Create each measure separately:

```dax
Orders = COUNTROWS(Sales)
Returned Orders = SUM(Sales[returned])
Completed Orders = [Orders] - [Returned Orders]
Customers = DISTINCTCOUNT(Sales[customer_id])
Net Revenue = DIVIDE(SUM(Sales[net_paise]), 100)
Gross Profit = DIVIDE(SUM(Sales[profit_paise]), 100)
Gross Margin = DIVIDE([Gross Profit], [Net Revenue])
Return Rate = DIVIDE([Returned Orders], [Orders])
Average Order Value = DIVIDE([Net Revenue], [Completed Orders])
```

Format Net Revenue, Gross Profit and Average Order Value in INR; Gross Margin and Return Rate as percentages. This AOV definition divides by completed orders, matching the underlying SQL report. Returned orders contribute zero net revenue and profit.

## Build the report

- KPI row: Net Revenue, Gross Profit, Orders, Average Order Value, Return Rate.
- Line chart: Net Revenue by month, using the order date's month hierarchy or correctly sorted month field.
- Bar charts: Net Revenue by category and region; top products by Net Revenue.
- Slicers: month/date, category, region and channel.
- Detail table: product, net revenue, gross profit and returned orders.

## Reconcile against the tested SQL output

Default unfiltered run:

| KPI | Expected value |
|---|---:|
| Orders | 1,195 |
| Customers | 295 |
| Returned orders | 97 |
| Net revenue | INR 3,675,989.75 |
| Gross profit | INR 1,629,469.75 |
| Return rate | 8.12% |
| Average order value | INR 3,347.90 |

Values come from the verified synthetic dataset (see `outputs/overview.csv` inside the extracted project). Validate filtering and measures inside the desktop application before adding a Power BI report to your résumé as a completed project.
