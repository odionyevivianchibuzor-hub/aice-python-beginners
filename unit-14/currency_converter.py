# Currency Conversion
print("\n======= CURRENCY CONVERSION ========")

# Collect amount from user
amount = float(input("Enter amount in Naira (NGN): "))

# Exchange Rate Variables
usd_rate = 1450
gbp_rate = 1950

# Convert Naira to other currency
usd = amount / usd_rate
gbp = amount / gbp_rate

# Display conversion rates
print("\n========CONVERSION RESULTS =========")
print(f"Amount in Naira: NGN {amount:,.2f}")
print(f"Amount in US Dollars: $ {usd:,.2f}")
print(f"Amount in GBP: £ {gbp:,.2f}")
