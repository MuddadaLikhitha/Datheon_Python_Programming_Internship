
# Investment Portfolio Tracker

## Project Overview
A Python-based application that helps users track their stock investments by calculating invested amounts, current portfolio values, and profit or loss.

## Features
- Validates stock ticker symbols using an S&P 500 dataset.
- Accepts stock buying prices and quantities.
- Accepts current stock prices from the user.
- Calculates invested amount and current market value.
- Calculates profit or loss and percentage returns.
- Displays a formatted portfolio summary.
- Exports portfolio results to a CSV file.
- Includes input validation for invalid and negative values.

## Technologies Used
- Python
- CSV module
- Dictionaries and loops
- Exception handling

## Project Files
- `portfolio.py` – Main application.
- `constituents.csv` – S&P 500 ticker dataset.
- `portfolio_summary.csv` – Generated portfolio report.

## How to Run
1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Run the following command:

   `python portfolio.py`

4. Enter the stock ticker, buying price, quantity, and current price when prompted.
5. View the generated `portfolio_summary.csv` file.

## Note
The S&P 500 dataset is used to validate ticker symbols. Current stock prices are entered manually by the user; live market-price integration is not included.

## Dataset Source
https://github.com/datasets/s-and-p-500-companies
