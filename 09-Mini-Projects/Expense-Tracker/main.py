expenses = []

def add_expense():
    category = input("Category: ").strip()
    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return
    expenses.append({"category": category or "Other", "amount": amount})
    print("Expense recorded.")

def list_expenses():
    if not expenses:
        print("No expenses recorded.")
        return
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['category']}: {expense['amount']:.2f}")

def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense  2. View expenses  3. Show total  4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            total = sum(item["amount"] for item in expenses)
            print(f"Total spending: {total:.2f}")
        elif choice == "4":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
