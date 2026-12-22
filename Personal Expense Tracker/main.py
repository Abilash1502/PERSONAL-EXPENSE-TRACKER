
from expense import add_expense
from reports import print_expenses, print_financial_report


def main():
    expenses = []
    budget = 0

    while True:
        print("\nPERSONAL EXPENSE TRACKER")
        print("1. Set Monthly Budget")
        print("2. Add Expense")
        print("3. View Expenses")
        print("4. Financial Report")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                amount = float(input("Enter monthly budget: "))

                if amount > 0:
                    budget = round(amount, 2)
                    print("Budget saved successfully!")
                else:
                    print("Enter an amount above 0.")

            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "2":
            add_expense(expenses)

        elif choice == "3":
            print_expenses(expenses)

        elif choice == "4":
            print_financial_report(budget, expenses)

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
