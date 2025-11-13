# Stock Portfolio Tracker

# Hardcoded dictionary for stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

portfolio = {}
total_value = 0

print("📊 Welcome to Stock Portfolio Tracker!\n")
print("Available stocks and their prices (USD):")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter the stock symbol and quantity you own.")
print("Type 'done' when finished.\n")

# User input for portfolio
while True:
    stock_name = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("⚠️ Stock not found. Please choose from the list above.\n")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    except ValueError:
        print("❌ Please enter a valid number.\n")

# Calculate total investment
for stock, quantity in portfolio.items():
    total_value += stock_prices[stock] * quantity

print("\n🧾 Portfolio Summary:")
for stock, quantity in portfolio.items():
    print(f"{stock} - {quantity} shares @ ${stock_prices[stock]} each = ${stock_prices[stock] * quantity}")

print(f"\n💵 Total Investment Value: ${total_value}")

# Optionally save results to a file
save = input("\nDo you want to save the result to 'portfolio.txt'? (yes/no): ").lower()
if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("------------------------\n")
        for stock, quantity in portfolio.items():
            file.write(f"{stock}: {quantity} shares @ ${stock_prices[stock]} each = ${stock_prices[stock] * quantity}\n")
        file.write(f"\nTotal Investment Value: ${total_value}\n")
    print("✅ Results saved successfully to 'portfolio.txt'!")

print("\n📈 Thank you for using the Stock Portfolio Tracker!")
