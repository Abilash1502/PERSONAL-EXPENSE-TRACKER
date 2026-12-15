from expense import add_expense
from reports import print_expenses, print_financial_report


def set_monthly_budget() -> float:
    """Prompt the user to set a valid monthly budget."""
    while True:
        raw_budget = input("Enter your monthly budget: ").strip()
        try:
            budget = float(raw_budget)
            if budget <= 0:
                print("Budget must be greater than 0. Please try again.")
                continue
            print(f"Monthly budget set to {budget:.2f}")
            return round(budget, 2)
        except ValueError:
            print("Invalid number. Please enter a valid budget amount.")


def main() -> None:
    expenses = []
    monthly_budget = 0.0

    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Set Monthly Budget")
        print("2. Add Expense")
        print("3. View All Expenses")
        print("4. Generate Financial Report")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            monthly_budget = set_monthly_budget()
        elif choice == "2":
            add_expense(expenses)
        elif choice == "3":
            print_expenses(expenses)
        elif choice == "4":
            print_financial_report(monthly_budget, expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
