
def calculate_total_expenses(expenses):
    total = 0

    for item in expenses:
        total = total + item["amount"]

    return round(total, 2)


def calculate_remaining_budget(budget, expenses):
    total = calculate_total_expenses(expenses)
    return round(budget - total, 2)


def group_by_category(expenses):
    totals = {}

    for item in expenses:
        category = item["category"]

        if category not in totals:
            totals[category] = 0

        totals[category] += item["amount"]

    return totals


def calculate_tax(expenses):
    total = calculate_total_expenses(expenses)
    tax = total * 5 / 100

    return round(tax, 2)
