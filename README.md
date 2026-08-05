# Company Financial Forecasting & DCF Valuation Model

A Python application that forecasts a company's financial performance under multiple growth scenarios and estimates its enterprise value using a simplified Discounted Cash Flow (DCF) model.

This project was built to strengthen my understanding of both Python programming and financial modeling by creating a practical application from scratch. Users can generate multi-year financial forecasts, compare optimistic, base, and pessimistic scenarios, visualize projected performance, and export the results for further analysis.

---

## Features

- Multi-year financial forecasting
- Optimistic, Base, and Pessimistic scenario analysis
- Revenue, Gross Profit, Operating Income, and Net Income projections
- Discounted Cash Flow (DCF) enterprise valuation
- Revenue and Net Income visualizations using Matplotlib
- Financial insights summary
- CSV export
- Input validation for both integers and decimal values

---

## Technologies Used

- Python
- Matplotlib
- CSV
- Git
- GitHub

---

## How It Works

1. Enter company financial assumptions including revenue, expenses, tax rate, and forecast length.
2. Provide annual revenue growth rates for pessimistic, base, and optimistic scenarios.
3. Generate projected income statements for each scenario.
4. Compare the financial performance across all scenarios.
5. Estimate enterprise value using a simplified DCF valuation model.
6. Visualize projected revenue and net income.
7. Export the complete forecast to a CSV file.

---

## Screenshots

### Financial Forecast

![Financial Forecast](screenshots/forecast.png)

### Scenario Comparison & Financial Insights

![Scenario Comparison](screenshots/comparison.png)

### Revenue Forecast

![Revenue Forecast](screenshots/revenue_graph.png)

### Net Income Forecast

![Net Income Forecast](screenshots/net_income_graph.png)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/brayhkyle/company-valuation-dashboard.git
```

Navigate into the project:

```bash
cd company-valuation-dashboard
```

Install the required package:

```bash
pip install matplotlib
```

Run the program:

```bash
python main.py
```

---

## Example Output

```
============================================================
BK — DCF VALUATION
============================================================

Estimated Enterprise Value: $1,642,358.74

============================================================
BK — FINANCIAL INSIGHTS
============================================================

Highest final-year net income scenario: Optimistic
Final-year net income: $116,832.56
```

---

## Skills Demonstrated

- Python programming
- Financial modeling
- Discounted Cash Flow (DCF) valuation
- Scenario analysis
- Data visualization
- File handling with CSV
- Input validation
- Modular software design

---

## Future Improvements

- Import financial statement data from CSV files
- Support live market data through an API
- Add additional valuation methods and financial ratios
- Build a graphical user interface
- Export reports to Excel or PDF

---

## Author

**Brayden Kyle**

Incoming University of Florida student interested in quantitative finance, software development, and financial technology.