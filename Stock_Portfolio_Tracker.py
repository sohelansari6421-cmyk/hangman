def run_portfolio_tracker():
    # 1. Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 400,
        "AMZN": 175
    }

    portfolio = []
    total_value = 0

    print("--- Stock Portfolio Tracker ---")
    print(f"Available stocks: {', '.join(stock_prices.keys())}\n")

    while True:
        symbol = input("Enter stock symbol (or 'done' to calculate): ").upper()
        if symbol == 'DONE':
            break
        
        if symbol in stock_prices:
            try:
                quantity = int(input(f"How many shares of {symbol} do you own? "))
                price = stock_prices[symbol]
                investment = quantity * price
                
                # Store data for the report
                portfolio.append(f"{symbol}: {quantity} shares @ ${price} = ${investment}")
                total_value += investment
            except ValueError:
                print("Invalid quantity. Please enter a whole number.")
        else:
            print(f"Sorry, we don't have the price for {symbol}.")

    # 2. Display Results
    print("\n--- Your Portfolio Summary ---")
    for item in portfolio:
        print(item)
    print(f"Total Portfolio Value: ${total_value}")

    # 3. File Handling (Optional)
    save_choice = input("\nSave results to file? (y/n): ").lower()
    if save_choice == 'y':
        with open("portfolio_report.txt", "w") as file:
            file.write("Stock Portfolio Report\n")
            file.write("-" * 25 + "\n")
            for item in portfolio:
                file.write(item + "\n")
            file.write("-" * 25 + "\n")
            file.write(f"TOTAL VALUE: ${total_value}")
        print("Report saved to 'portfolio_report.txt'!")

if __name__ == "__main__":
    run_portfolio_tracker()