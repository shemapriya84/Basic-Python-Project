# Simple Expense Tracker

expenses = []

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative!")
        else:
            expenses.append({
                "name": name,
                "amount": amount
            })

            print("Expense added successfully!")

    elif choice == "2":

        print("\nYour Expenses:")

        if len(expenses) == 0:
            print("No expenses found.")

        else:
            for expense in expenses:
                print(expense["name"], "-", expense["amount"])

    elif choice == "3":

        total = 0

        for expense in expenses:
            total = total + expense["amount"]

        print("Total Expenses =", total)

    elif choice == "4":

        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")