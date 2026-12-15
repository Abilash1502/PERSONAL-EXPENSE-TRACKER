def calculate_total_expenses(expenses: list) -> float:
    """Return the sum of all recorded expense amounts."""
    return round(sum(item["amount"] for item in expenses), 2)


def calculate_remaining_budget(budget: float, expenses: list) -> float:
    """Return the remaining monthly budget (can be negative if overspent)."""
    total_spent = calculate_total_expenses(expenses)
    return round(budget - total_spent, 2)


def group_by_category(expenses: list) -> dict:
    """Return a dictionary mapping each category to its total spending."""
    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = round(totals.get(cat, 0.0) + item["amount"], 2)
    return totals
