# Retail Sales & Customer Analytics

An AI-assisted, reproducible data analyst portfolio project using synthetic 2026 retail data. No real client or customer information is included.

## Deliverables
- [Complete project ZIP](Anshuman_Kumar_Retail_Analytics_Project.zip): Python/Pandas pipeline, SQLite database, eight SQL queries, CSV data and reports, dashboard, workbook, tests and documentation.
- [Excel reporting workbook](retail_analysis.xlsx): SUMIFS, region/category dropdowns and monthly KPI formulas.
- [Interactive dashboard](retail_dashboard.html): download and open locally in your browser; select month, region, product category and channel.

## Demonstrated workflow
- Audit 1,220 simulated raw rows; remove 20 duplicates and reject 5 invalid records, leaving 1,195 orders.
- Analyze monthly revenue, product rankings, category/region performance, customer repeats and RFM using joins, CTEs and SQL window functions.
- Reconcile SQL totals with Pandas; all eight automated tests passed.
- Report net revenue, gross profit, average order value and return rate using an Excel report and browser dashboard.

## Reproduce
Unzip the project and run `python -m pip install -r requirements.txt`, `python src/analytics.py`, and `python -m unittest discover -s tests -v` from its project directory. Open `outputs/retail_dashboard.html`. The Excel workbook is a snapshot of default synthetic data with live filters and formulas.

Financial figures are simulated, not actual business impact. The project was built with AI assistance; review and reproduce the implementation before interviews.
