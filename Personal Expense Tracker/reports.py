from calculations import (
    calculate_remaining_budget,
    calculate_total_expenses,
    group_by_category,
)


def print_expenses(expenses: list) -> None:
    """Display all recorded expenses in a simple table."""
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- Recorded Expenses ---")
    for idx, item in enumerate(expenses, start=1):
        print(
            f"{idx}. [{item['date']}] {item['category']} | "
            f"{item['amount']:.2f} | {item['description']}"
        )


def print_financial_report(budget: float, expenses: list) -> None:
    """Generate, print, and save a summary financial report to a txt file."""
    total_spent = calculate_total_expenses(expenses)
    remaining = calculate_remaining_budget(budget, expenses)
    category_totals = group_by_category(expenses)

    lines = [
        "========== FINANCIAL REPORT ==========",
        f"Monthly Budget : {budget:.2f}",
        f"Total Spent    : {total_spent:.2f}",
        f"Remaining      : {remaining:.2f}",
    ]

    if budget > 0 and remaining < 0:
        lines.append("Status         : Over budget!")
    elif budget > 0:
        lines.append("Status         : Within budget")
    else:
        lines.append("Status         : Monthly budget not set")

    lines.append("")
    lines.append("Spending by Category:")
    if not category_totals:
        lines.append("  No expenses recorded.")
    else:
        for category, amount in category_totals.items():
            lines.append(f"  - {category}: {amount:.2f}")
    lines.append("======================================")

    report_text = "\n".join(lines)
    print("\n" + report_text)

    with open("financial_report.txt", "w", encoding="utf-8") as file:
        file.write(report_text + "\n")
    print("Report saved to financial_report.txt")
