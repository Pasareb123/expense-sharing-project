

print("Welcome to the Expense Sharing App!\n")

# Dictionary to store each friend's balance
balances = {}

def add_friend():
    name = input("Enter the friend's name to add: ").strip()
    if name in balances:
        print(f"{name} is already added.")
    else:
        balances[name] = 0.0
        print(f"{name} has been added.")

def record_expense():
    payer = input("Who paid the expense? ").strip()
    if payer not in balances:
        print(f"{payer} is not in the friend list. Please add them first.")
        return
    
    try:
        amount = float(input("Enter the total amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    participants = input("Enter the names of people sharing the expense, separated by commas: ")
    participants = [p.strip() for p in participants.split(",")]

    # Validate participants
    for p in participants:
        if p not in balances:
            print(f"{p} is not in the friend list. Please add them first.")
            return

    share = round(amount / len(participants), 2)

    for p in participants:
        if p != payer:
            balances[p] -= share
            balances[payer] += share

    print(f"Expense recorded. Each person owes {share}.")

def show_balances():
    print("\nCurrent balances:")
    for friend, balance in balances.items():
        if balance > 0:
            print(f"{friend} is owed ${balance:.2f}")
        elif balance < 0:
            print(f"{friend} owes ${-balance:.2f}")
        else:
            print(f"{friend} is settled up")
    print()

def main():
    while True:
        print("Options:")
        print("1. Add friend")
        print("2. Record expense")
        print("3. Show balances")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_friend()
        elif choice == "2":
            record_expense()
        elif choice == "3":
            show_balances()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
