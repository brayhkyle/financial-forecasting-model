import csv
import matplotlib.pyplot as plt

def get_valid_number(prompt, minimum=0, maximum=None):
    """Ask the user for a valid number within an optional range."""
    while True:
        try:
            value = float(input(prompt))

            if value < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Please enter a number less than or equal to {maximum}.")
                continue

            return value

        except ValueError:
            print("Please enter a valid number.")

def get_valid_integer(prompt, minimum=0, maximum=None):
    """Ask the user for a valid integer within an optional range."""
    while True:
        try:
            value = int(input(prompt))

            if value < minimum:
                print(f"Please enter an integer greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Please enter an integer less than or equal to {maximum}.")
                continue

            return value

        except ValueError:
            print("Please enter a valid integer.")


def create_forecast(
    starting_revenue,
    revenue_growth_rate,
    cogs_percentage,
    operating_expense_percentage,
    tax_rate,
    forecast_years
):
    """Create a projected income statement for multiple years."""

    forecast = []
    revenue = starting_revenue

    for year in range(1, forecast_years + 1):
        revenue *= 1 + revenue_growth_rate

        cogs = revenue * cogs_percentage
        gross_profit = revenue - cogs

        operating_expenses = revenue * operating_expense_percentage
        operating_income = gross_profit - operating_expenses

        # Prevent taxes from being applied when the company loses money.
        taxes = max(operating_income * tax_rate, 0)
        net_income = operating_income - taxes

        net_profit_margin = net_income / revenue if revenue > 0 else 0

        year_data = {
            "year": year,
            "revenue": revenue,
            "cogs": cogs,
            "gross_profit": gross_profit,
            "operating_expenses": operating_expenses,
            "operating_income": operating_income,
            "taxes": taxes,
            "net_income": net_income,
            "net_profit_margin": net_profit_margin
        }

        forecast.append(year_data)

    return forecast


def display_forecast(company_name, scenario_name, forecast):
    """Display one scenario's projected income statement."""

    print("\n" + "=" * 90)
    print(
        f"{company_name.upper()} — "
        f"{scenario_name.upper()} SCENARIO"
    )
    print("=" * 90)

    print(
        f"{'Year':<8}"
        f"{'Revenue':>16}"
        f"{'Gross Profit':>18}"
        f"{'Operating Income':>20}"
        f"{'Net Income':>16}"
        f"{'Net Margin':>12}"
    )

    print("-" * 90)

    for year_data in forecast:
        print(
            f"{year_data['year']:<8}"
            f"${year_data['revenue']:>15,.2f}"
            f"${year_data['gross_profit']:>17,.2f}"
            f"${year_data['operating_income']:>19,.2f}"
            f"${year_data['net_income']:>15,.2f}"
            f"{year_data['net_profit_margin']:>11.1%}"
        )


def save_forecast_to_csv(company_name, scenarios):
    file_name = f"{company_name}_forecast.csv"
    with open(file_name, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([
            "Scenario",
            "Year",
            "Revenue",
            "Gross Profit",
            "Operating Income",
            "Net Income",
            "Net Profit Margin"
        ])
        for scenario_name, forecast in scenarios.items():

            for year_data in forecast:
                writer.writerow([
                    scenario_name,
                    year_data["year"],
                    year_data["revenue"],
                    year_data["gross_profit"],
                    year_data["operating_income"],
                    year_data["net_income"],
                    year_data["net_profit_margin"]])
    print(f"\n{company_name.capitalize()} Forecast Saved to {file_name}")


def display_financial_insights(company_name, scenarios):
    best_scenario = None
    highest_net_income = None

    for scenario_name, forecast in scenarios.items():
        final_year = forecast[-1]
        final_net_income = final_year["net_income"]

        if highest_net_income is None or final_net_income > highest_net_income:
            highest_net_income = final_net_income
            best_scenario = scenario_name

    print("\n" + "=" * 60)
    print(f"{company_name.upper()} — FINANCIAL INSIGHTS")
    print("=" * 60)

    print(f"Highest final-year net income scenario: {best_scenario}")
    print(f"Final-year net income: ${highest_net_income:,.2f}")


def display_scenario_comparison(company_name, scenarios):
    """Compare the final forecast year for all scenarios."""

    print("\n" + "=" * 78)
    print(f"{company_name.upper()} — FINAL-YEAR SCENARIO COMPARISON")
    print("=" * 78)

    print(
        f"{'Scenario':<15}"
        f"{'Revenue':>18}"
        f"{'Operating Income':>22}"
        f"{'Net Income':>18}"
    )

    print("-" * 78)

    for scenario_name, forecast in scenarios.items():
        final_year = forecast[-1]

        print(
            f"{scenario_name:<15}"
            f"${final_year['revenue']:>17,.2f}"
            f"${final_year['operating_income']:>21,.2f}"
            f"${final_year['net_income']:>17,.2f}"
        )

def calculate_dcf(forecast, tax_rate, discount_rate, terminal_growth_rate):
    """Calculate the company's estimated enterprise value using a simplified DCF model."""

    discounted_cash_flows = []
    if discount_rate <= terminal_growth_rate:
        raise ValueError(
            "Discount rate must be greater than terminal growth rate."
        )
    for year_data in forecast:
        free_cash_flow = year_data["operating_income"] * (1 - tax_rate)
        discount_factor = (1 + discount_rate) ** year_data["year"]
        present_value = free_cash_flow / discount_factor
        discounted_cash_flows.append(present_value)

    final_year = forecast[-1]

    final_year_free_cash_flow = (
            final_year["operating_income"] * (1 - tax_rate)
    )

    present_value_of_forecast = sum(discounted_cash_flows)
    terminal_value = (
                             final_year_free_cash_flow * (1 + terminal_growth_rate)
                     ) / (
                             discount_rate - terminal_growth_rate
                     )
    terminal_discount_factor = (
                                       1 + discount_rate
                               ) ** final_year["year"]

    present_value_of_terminal_value = (
            terminal_value / terminal_discount_factor
    )
    enterprise_value = (
            present_value_of_forecast
            + present_value_of_terminal_value
    )

    return enterprise_value


def graph_scenarios(company_name, scenarios, metric_key, metric_label):
    plt.figure()
    for scenario_name, forecast in scenarios.items():
        years = []
        metric_values = []

        for year_data in forecast:
            years.append(year_data["year"])
            metric_values.append(year_data[metric_key])
        plt.plot(years, metric_values, marker="o", label=scenario_name)
    plt.title(f"{company_name} {metric_label} Forecast")
    plt.xlabel("Forecast Year")
    plt.ylabel(f"{metric_label} ($)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def main():
    print("=" * 60)
    print("COMPANY FINANCIAL FORECASTING MODEL")
    print("=" * 60)

    company_name = input("Enter the company name: ").strip()

    starting_revenue = get_valid_number(
        "Enter the company's current annual revenue: $",
        minimum=0
    )

    cogs_percentage = get_valid_number(
        "Enter COGS as a percentage of revenue (%): ",
        minimum=0,
        maximum=100
    ) / 100

    operating_expense_percentage = get_valid_number(
        "Enter operating expenses as a percentage of revenue (%): ",
        minimum=0,
        maximum=100
    ) / 100

    tax_rate = get_valid_number(
        "Enter the expected tax rate (%): ",
        minimum=0,
        maximum=100
    ) / 100

    forecast_years = get_valid_integer(
        "Enter the number of years to forecast: ",
        minimum=1
    )

    print("\nEnter the annual revenue growth rate for each scenario.")

    pessimistic_growth = get_valid_number(
        "Pessimistic growth rate (%): ",
        minimum=-100
    ) / 100

    base_growth = get_valid_number(
        "Base growth rate (%): ",
        minimum=-100
    ) / 100

    optimistic_growth = get_valid_number(
        "Optimistic growth rate (%): ",
        minimum=-100
    ) / 100

    scenario_growth_rates = {
        "Pessimistic": pessimistic_growth,
        "Base": base_growth,
        "Optimistic": optimistic_growth
    }

    scenarios = {}

    for scenario_name, growth_rate in scenario_growth_rates.items():
        forecast = create_forecast(
            starting_revenue,
            growth_rate,
            cogs_percentage,
            operating_expense_percentage,
            tax_rate,
            forecast_years
        )

        scenarios[scenario_name] = forecast

    for scenario_name, forecast in scenarios.items():
        display_forecast(
            company_name,
            scenario_name,
            forecast
        )

    discount_rate = get_valid_number(
        "Enter the discount rate (%): ",
        minimum=0
    ) / 100

    terminal_growth_rate = get_valid_number(
        "Enter the terminal growth rate (%): ",
        minimum=0
    ) / 100

    base_forecast = scenarios["Base"]

    try:
        enterprise_value = calculate_dcf(
            base_forecast,
            tax_rate,
            discount_rate,
            terminal_growth_rate
        )

        print("\n" + "=" * 60)
        print(f"{company_name.upper()} — DCF VALUATION")
        print("=" * 60)
        print(f"Estimated enterprise value: ${enterprise_value:,.2f}")

    except ValueError as error:
        print(error)

    display_scenario_comparison(company_name, scenarios)
    display_financial_insights(company_name, scenarios)
    graph_scenarios(company_name, scenarios, "revenue", "Revenue")
    graph_scenarios(company_name, scenarios, "net_income", "Net Income")
    save_forecast_to_csv(company_name, scenarios)

if __name__ == "__main__":
    main()