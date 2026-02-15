expenses = []
currency = "zł"

def add_expense():
    category = input("Enter category: ")
    try:
        amount = float(input("Enter amount: "))
        expenses.append({"category": category, "amount": amount})
        print("Expense added!")
    except ValueError:
        print("Invalid number.")

def select_currency():
    global currency
    
    print("\nSelect currency:")
    print("1. PLN (zł)")
    print("2. USD ($)")
    print("3. EUR (€)")

    choice = input("Choose currency:")

    if choice == "1":
       currency = "zł"
    elif choice == "2":
        currency = "$"
    elif choice == "3":
        currency = "€"
    else: 
        print("Invalid choice.")
        return
    
    print("Currency set to:", currency)

def view_expenses():
    if not expenses:
        print("No expenses.")
        return

    print("\nExpenses:")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['category']} - {exp['amount']} {currency}")

def delete_expense():
    view_expenses()
    if not expenses:
        return

    try:
        num = int(input("Enter number to delete: ")) - 1
        if 0 <= num < len(expenses):
            removed = expenses.pop(num)
            print("Deleted:", removed["category"])
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid input.")

def total_expenses():
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total spent: {total} {currency}")

while True:
    print("\n=== EXPENSE TRACKER ===")
    print("1. Add Expense")
    print("2. Select currency")
    print("3. View Expenses")
    print("4. Delete Expense")
    print("5. Total")
    print("6. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        select_currency() 
    elif choice == "3":
        view_expenses()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        total_expenses()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")

with open("expenses.txt", "w") as file:
    for exp in expenses:
        file.write(f"{exp['category']},{exp['amount']}\n")
