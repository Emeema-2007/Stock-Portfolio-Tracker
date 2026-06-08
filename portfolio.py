print("=== Stock Portfolio Tracker ===")

stocks = {
    "APPLE": 180,
    "TSLA": 250,
    "GOOGLE": 140
}

total_investment = 0

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))

        investment = stocks[stock_name] * quantity
        total_investment += investment

        print(f"Investment in {stock_name}: ${investment}")

    else:
        print("Stock not found!")

print("\nTotal Investment Value: $", total_investment)

file = open("portfolio.txt", "w")
file.write(f"Total Investment Value: ${total_investment}")
file.close()

print("Result saved in portfolio.txt")