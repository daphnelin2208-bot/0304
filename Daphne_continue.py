#
# Daphne, 2026/03/04
# Daphne_continue.py
# Test continue command to skip negative nubers
#

# continue _ skip the current iteration
transactions = [200, -50, 450, -30, 1200, 80]

print("Positive transactions only:")
for t in transactions:
    if t < 0:
        continue
    print(f"  ${t:,}")