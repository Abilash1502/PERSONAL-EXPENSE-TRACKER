
from calculations import calculate_total_expenses
from calculations import calculate_remaining_budget
from calculations import group_by_category
from calculations import calculate_tax


def print_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    for item in expenses:
        print("Date:", item["date"])
        print("Category:", item["category"])
        print("Amount:", item["amount"])
        print("Description:", item["description"])
        print("--------------------")


def print_financial_report(budget, expenses):
    total = calculate_total_expenses(expenses)
    remaining = calculate_remaining_budget(budget, expenses)
    categories = group_by_category(expenses)
    tax = calculate_tax(expenses)

    lines = []
    lines.append("FINANCIAL REPORT")
    lines.append("--------------------")
    lines.append("Monthly Budget: " + str(budget))
    lines.append("Total Expenses: " + str(total))
    lines.append("Tax Amount (5%): " + str(tax))
    lines.append("Remaining Budget: " + str(remaining))

    lines.append("")
    lines.append("Category Expenses:")

    if not categories:
        lines.append("No expenses found.")
    else:
        for category in categories:
            lines.append(category + ": " + str(categories[category]))

    report = "\n".join(lines)

    print(report)

    file = open("financial_report.txt", "w")
    file.write(report)
    file.close()

    print("Report saved successfully!")
