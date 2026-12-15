from datetime import date


def create_expense(amount: float, category: str, description: str) -> dict:
    """Create a single expense record as a dictionary."""
    return {
        "date": date.today().isoformat(),
        "amount": round(amount, 2),
        "category": category.strip().title(),
        "description": description.strip(),
    }


def add_expense(expenses: list) -> None:
    """Prompt the user for expense details and append to the list."""
    while True:
        raw_amount = input("Enter expense amount: ").strip()
        try:
            amount = float(raw_amount)
            if amount <= 0:
                print("Amount must be greater than 0. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid number. Please enter a valid amount.")

    category = (
        input("Enter category (e.g., Food, Travel, Bills): ").strip()
        or "General"
    )
    description = (
        input("Enter short description: ").strip() or "No description"
    )

    record = create_expense(amount, category, description)
    expenses.append(record)
    print(
        f"Added: {record['category']} - {record['amount']:.2f} "
        f"({record['description']})"
    )
