# Reflection
#
# 1. In Exercise 3 you saw the difference between .get() and bracket
# notation. When in real work would you use each one, and what's your
# rule of thumb for choosing?
# I would use .get() when a key might be missing, like an optional email
# or phone number in customer data, because it returns a default instead
# of crashing the program. I would use bracket notation when a key is
# required, like a customer name or tier, because a KeyError there tells
# me the data is broken and needs attention. My rule of thumb is:
# optional data gets .get(), required data gets brackets.
#
# 2. Exercise 8 asked you to build a summary dictionary with a loop.
# What does this pattern remind you of from Excel, and why might the
# Python version be more useful for large datasets?
# This pattern reminds me of a SUMIF or a pivot table in Excel, where
# amounts are grouped and added up by a category like region. The Python
# version is more useful for large datasets because the same loop runs
# over any number of transactions without dragging formulas or rebuilding
# a pivot table by hand. It is also repeatable: rerunning the script on
# new data gives the same summary the same way every time.

# --- Exercise 1: One customer ---
customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1250.00,
}
print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

# --- Exercise 2: Update and add ---
customer["phone"] = "555-123-4567"
print(customer)
customer["tier"] = "platinum"
print(customer)
del customer["email"]
print(customer)

# --- Exercise 3: Safe lookup ---
email = customer.get("email", "no email on file")
print(email)
try:
    print(customer["email"])
except KeyError:
    print("KeyError: 'email' not found - bracket notation raises an error for a missing key")

# --- Exercise 4: Iterate ---
for key, value in customer.items():
    print(f"{key}: {value}")
# Iterating without .items() - for key in customer - gives only the keys,
# one at a time, not the values. You would then have to look up each value
# yourself with customer[key]. With .items() you get each key and its value
# together in every step of the loop.
for key in customer:
    print(key)

# --- Exercise 5: Lookup table ---
tier_discounts = {"bronze": 0, "silver": .05, "gold": .10, "platinum": .15}
tier = customer["tier"]
discount = tier_discounts.get(tier, 0)
final_price = 200 * (1 - discount)
print(f"Tier: {tier}")
print(f"Discount: {discount:.0%}")
print(f"Final price: ${final_price:.2f}")

# --- Exercise 6: List of dicts ---
customers = [
    {"name": "Alice", "tier": "platinum", "ytd_spend": 1250.00},
    {"name": "Bob", "tier": "gold", "ytd_spend": 640.00},
    {"name": "Carol", "tier": "silver", "ytd_spend": 210.00},
]
for person in customers:
    rate = tier_discounts.get(person["tier"], 0)
    discount_amount = 300 * rate
    print(f"{person['name']} | Tier: {person['tier']} | Discount on $300: ${discount_amount:.2f}")

# --- Exercise 7: Nested catalog ---
catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8},
}
for product, details in catalog.items():
    if details["stock"] < 20:
        print(f"LOW STOCK: {product} - only {details['stock']} left")

# --- Exercise 8: Sales by region ---
transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]
summary = {}
for transaction in transactions:
    region = transaction["region"]
    summary[region] = summary.get(region, 0) + transaction["amount"]
for region in sorted(summary):
    print(f"{region}: {summary[region]}")
