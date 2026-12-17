principal = 1000.0
rate = 0.07

print("INVESTMENT GROWTH PROGRAM")
print("-------------------------")
print("Initial Investment: ${principal:,.2f}")
print("Annual Return Rate: {rate * 100:.0f}%")
print("\nInvestment Growth by Year:")
print("-------------------------")

for year in range(1, 31):
    amount = principal * (1 + rate) ** year

    print(f"Year {year:2}: ${amount:,.2f}")

    if year in (10, 20, 30):
        print(f"*** {year}-YEAR TOTAL: ${amount:,.2f} ***")

print("\nInvestment calculation complete.")