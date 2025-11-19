# daily_expense_tracker.py

expenses = []

def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (e.g., food, transport, bills): ")
    description = input("Enter description: ")
    expenses.append({"amount": amount, "category": category, "description": description})
    print("Expense added successfully!\n")

def view_summary():
    total = sum(item["amount"] for item in expenses)
    print(f"\n Total Expenses: KES {total:.2f}\n")
    category_summary = {}
    for item in expenses:
        category_summary[item["category"]] = category_summary.get(item["category"], 0) + item["amount"]
    print(" Category Breakdown:")
    for cat, amt in category_summary.items():
        print(f"  - {cat}: KES {amt:.2f}")

def main():
    while True:
        print("\n--- DAILY EXPENSE TRACKER ---")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_summary()
        elif choice == '3':
            print(" Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
