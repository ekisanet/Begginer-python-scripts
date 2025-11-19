# simple_atm.py

balance = 0.0

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    balance += amount
    print(f"Deposited KES {amount:.2f}. New balance: KES {balance:.2f}\n")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount <= balance:
        balance -= amount
        print(f" Withdrawn KES {amount:.2f}. Remaining balance: KES {balance:.2f}\n")
    else:
        print(" Insufficient funds!\n")

def check_balance():
    print(f" Current balance: KES {balance:.2f}\n")

def main():
    while True:
        print("\n--- SIMPLE ATM SYSTEM ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            deposit()
        elif choice == '2':
            withdraw()
        elif choice == '3':
            check_balance()
        elif choice == '4':
            print(" Thank you for using our ATM!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
