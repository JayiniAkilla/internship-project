stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 320,
    "GOOGLE": 140,
    "AMZN": 130
}
portfolio = {}
total_investment = 0
print("====== WELCOME TO STOCK PORTFOLIO TRACKER ======")
while True:
   stock_name = input("\nEnter stock name (or 'exit' to finish): ").upper()
   if stock_name == 'DONE':    
         break
   if stock_name not in stock_prices:
        print("Stock not avaliablein database. Please try again.")
        continue
   try:
        quantity = int(input("Enter Quantity: "))
        if quantity <= 0:
            print("Quantity must be a greater than zero.")
            continue
   except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue
   portfolio[stock_name] = quantity
print("\n====== PORTFOLIO SUMMARY ======")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment
    print(f"{stock} -> {quantity} shares x ${price} = ${investment}")
print("\nTotal Investment Value =  $",total_investment)
with open("portfolio_summary.txt", "w") as file:
    file.write("====== STOCKPORTFOLIO SUMMARY ======\n\n")
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = price * quantity
        file.write(f"{stock} -> {quantity} shares x ${price} = ${investment}\n")
    file.write(f"\nTotal Investment Value =  ${total_investment}\n")
print("\nPortfolio saved to 'portfolio_summary.txt'")