

items = []


for i in range(1, 6):
    print(f"\nItem {i}")
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter unit price: "))

    items.append({
        "name": name,
        "quantity": quantity,
        "price": price
    })

print("\n INVENTORY TABLE -")
print(f"{'Product':15} {'Quantity':10} {'Unit Price':12} {'Total Value'}")
print("--")

grand_total = 0

for item in items:
    total_value = item["quantity"] * item["price"]
    grand_total += total_value

    print(f"{item['name']:15} {item['quantity']:10} {item['price']:12.2f} {total_value:.2f}")

print("-")
print(f"{'GRAND TOTAL':39} {grand_total:.2f}")
