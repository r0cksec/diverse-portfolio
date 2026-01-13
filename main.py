import csv

MAX_WEIGHT = 0.20 #20% cap per holding 

portfolio = []

with open("portfolio.csv", "r", newline="") as f:
    Reader = csv.DictReader(f)
    print(Reader)

    for row in Reader:
        Ticker = row["Ticker"]
        Shares = float(row["Shares"])
        Price = float(row["Price"])

        asset_type = row["AssetType"].strip()
        sector = row["Sector"].strip()
        
        value = Shares * Price
        
        holding = {
            "Ticker": Ticker,
            "Shares": Shares,
            "Price": Price,
            "value": value,
            "asset_type": asset_type,
            "sector":sector,
        }
        
        portfolio.append(holding)

watchlist = []

with open("watchlist.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        watchlist.append(row["Ticker"].strip().upper())

owned = {h["Ticker"] for h in portfolio}

candidates = [t for t in watchlist if t not in owned]
print("Candidates to buy:", candidates)

total_value = 0.0
for h in portfolio:
    total_value += h["value"]

for h in portfolio:
    weight = h["value"] / total_value
    weight_pct = weight * 100
    
    if weight > MAX_WEIGHT:                    #checks if the holding exceeds 20%
        print(f"{h['Ticker']} is OVERWEIGHT: {weight_pct:.2f}%")
        
        needed_extra = (h["value"] / MAX_WEIGHT) - total_value
        print(f"To bring it down to {MAX_WEIGHT*100:.0f}%, add about ${needed_extra:.2f} to OTHER assets.")


    else:
        print(f"{h['ticker']} is ok: {weight_pct:.2f}%")

type_totals = {}

for h in portfolio:
    t = h["asset_type"]
    type_totals[t] = type_totals.get(t, 0.0) + h["value"]

for t, v in type_totals.items():
    pct = (v / total_value) * 100
    print(f"{t}: {pct:.2f}%")


print("Total portfolio value:", total_value)





