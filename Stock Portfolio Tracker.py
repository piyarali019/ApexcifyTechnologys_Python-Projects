stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140
}

total = 0
report = []

print("📊 Stock Portfolio Tracker\n")

for i in range(3):
    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in stocks:
        value = stocks[name] * qty
        total += value
        report.append(f"{name} x {qty} = {value}")
        print(f"✅ Added: {value}")
    else:
        print("❌ Stock not found")

print("\n💰 Total Investment:", total)

# Save report
with open("portfolio.txt", "w") as f:
    for line in report:
        f.write(line + "\n")
    f.write(f"\nTotal Investment: {total}")

print("📁 Report saved to portfolio.txt")