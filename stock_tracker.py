stock_prices = {
    "AAPL" : 180,
    "TSLA" : 250,
    "MSFT" : 400,
    "GOOG" : 170
}

total = 0

while True:

    stock = input("Enter stock name(or type 'done' to 'finish'): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity

        total += investment

        print("Investment =", investment)

    else:
        print("Stock not found.")

print("\nTotal Investment =", total)                    

file = open("portfolio.txt", "w")

file.write("Total Investment = " + str(total))

file.close()

print("Result saved to portfolio.txt")