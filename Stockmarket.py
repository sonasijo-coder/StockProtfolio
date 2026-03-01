stock_prices =  {

    "AApl" : 180,
    "TSLA" : 250,
    "GOOG" : 140,
    "MSFT" : 320

}

total_investment = 0

print(" Welcome to Stock Portfolio Tracker")

while True :
     stock_name = input("Enter stock name (or type 'done' to finish):").upper()

     if stock_name == "DONE":
         break

     if stock_name in stock_prices:

         quantity = int(input("Enter quantity:"))

         price = stock_prices[stock_name]

         investment = price * quantity

         total_investment += investment

         print(f"{stock_name}INVESTMENT: {investment}")
    
     else:
         print("Stock not found in our list!")

print("=======================================================")

print("Total Investment value:",total_investment)


