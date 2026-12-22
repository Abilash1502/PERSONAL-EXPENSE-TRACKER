
from datetime import date


def add_expense(expenses):
    amount = float(input("Enter expense amount: "))

    if amount <= 0:
        print("Enter an amount above 0.")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")

    item = {
        "date": str(date.today()),
        "amount": round(amount, 2),
        "category": category,
        "description": description
    }

    expenses.append(item)

    print("Expense added successfully!")
