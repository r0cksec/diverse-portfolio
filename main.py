import csv

portfolio = []

with open("portfolio.csv", "r", newline="") as f:
    Reader = csv.DictReader(f)
    print(Reader)

    for row in Reader:
        Ticker = row["Ticker"]
        Shares = float(row["Shares"])
        Price = float(row["Price"])

        value = Shares * Price
        

        holding = {
            "Ticker": Ticker,
            "Shares": Shares,
            "Price": Price,
            "value": value,
        }

        portfolio.append(holding)

total_value = 0.0
for h in portfolio:
    total_value += h["value"]

for h in portfolio:
    weight = h["value"] / total_value
    print(h["Ticker"], "weight:", weight) 

print("Total portfolio value:", total_value)





