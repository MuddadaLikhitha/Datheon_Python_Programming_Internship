import csv
def load_valid_tickers():
    with open("constituents.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        valid_tickers = {
            row["Symbol"].strip().upper()
            for row in reader
        }

    return valid_tickers


valid_tickers = load_valid_tickers()

portfolio = {}
num_stocks = int(input("How many different stocks do you want to add? "))
for i in range(num_stocks):
    while True:
        ticker = input(f"Enter ticker symbol for stock {i + 1}: ").strip().upper()

        if ticker in valid_tickers:
            break
        else:
            print("Invalid ticker symbol! Please enter a valid S&P 500 ticker.")
    while True:
        try:
            buy_price = float(input(f"Enter buying price for {ticker}: "))

            if buy_price > 0:
                break
            else:
             print("Buying price must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")
    while True:
        try:
            quantity = int(input(f"Enter number of shares for {ticker}: "))

            if quantity > 0:
                break
            else:
                print("Quantity must be greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")
    while True:
        try:
            current_price = float(input(f"Enter current price for {ticker}: "))

            if current_price > 0:
                break
            else:
                print("Current price must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")
    portfolio[ticker] = {
    "buy_price": buy_price,
    "quantity": quantity,
    "current_price": current_price
}
total_investment = 0
total_current_value = 0
print("\n" + "=" * 70)
print(f"{'STOCK':<10} {'INVESTED':>12} {'CURRENT VALUE':>15} {'GAIN/LOSS':>12} {'RETURN':>10}")
print("-" * 70)
for ticker, details in portfolio.items():
    invested = details["buy_price"] * details["quantity"]

    current_value = details["current_price"] * details["quantity"]

    total_investment += invested
    total_current_value += current_value
    profit_loss = current_value - invested

    percentage = (profit_loss / invested) * 100
    print(f"{ticker:<10} {invested:>12.2f} {current_value:>15.2f} {profit_loss:>12.2f} {percentage:>9.2f}%")
print("\n----- PORTFOLIO SUMMARY -----")
print(f"Total Investment: {total_investment:.2f}")
print(f"Total Current Value: {total_current_value:.2f}")
print(f"Overall Profit/Loss: {total_current_value - total_investment:.2f}")
with open("portfolio_summary.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Stock",
        "Buy Price",
        "Quantity",
        "Current Price",
        "Invested Amount",
        "Current Value",
        "Profit/Loss",
        "Gain/Loss Percentage"
    ])

    for ticker, details in portfolio.items():
        invested = details["buy_price"] * details["quantity"]
        current_value = details["current_price"] * details["quantity"]
        profit_loss = current_value - invested
        percentage = (profit_loss / invested) * 100

        writer.writerow([
            ticker,
            details["buy_price"],
            details["quantity"],
            details["current_price"],
            invested,
            current_value,
            profit_loss,
            percentage
        ])

print("\nPortfolio summary saved to portfolio_summary.csv")