"""Student Expense Tracker"""

import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount", "note"]
CATEGORIES = ["Food", "Travel", "Books", "Fees", "Entertainment", "Other"]


def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["amount"] = float(row["amount"])
    return rows


def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def get_amount(message):
    while True:
        try:
            amount = float(input(message))
            if 0 < amount < float("inf"):
                return amount
            print("Amount must be greater than 0.")
        except ValueError:
            print("Please enter a number only.")


def add_expense(expenses):
    for i, name in enumerate(CATEGORIES, 1):
        print(f"{i}. {name}")
    choice = input("Category number: ").strip()
    if choice not in [str(i) for i in range(1, len(CATEGORIES) + 1)]:
        print("Invalid category.")
        return
    expenses.append({
        "date": date.today().isoformat(),
        "category": CATEGORIES[int(choice) - 1],
        "amount": get_amount("Amount (Rs): "),
        "note": input("Note: ").strip(),
    })
    save_expenses(expenses)
    print("Expense added.")


def view_expenses(expenses):
    if not expenses:
        print("No records found.")
        return
    for i, e in enumerate(expenses, 1):
        print(f"{i}. {e['date']} | {e['category']} | "
              f"Rs {e['amount']:.2f} | {e['note']}")


def show_summary(expenses):
    """Category-wise total for this month and budget check."""
    month = date.today().isoformat()[:7]
    totals = {}
    for e in expenses:
        if e["date"].startswith(month):
            totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    total = sum(totals.values())
    for category, amount in totals.items():
        print(f"{category}: Rs {amount:.2f}")
    print(f"This month's total: Rs {total:.2f}")

    budget = get_amount("Enter your monthly budget: ")
    if total > budget:
        print(f"You exceeded your budget by Rs {total - budget:.2f}!")
    else:
        print(f"Rs {budget - total:.2f} remaining.")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return
    choice = input("Enter the number to delete: ").strip()
    if choice in [str(i) for i in range(1, len(expenses) + 1)]:
        expenses.pop(int(choice) - 1)
        save_expenses(expenses)
        print("Expense deleted.")
    else:
        print("Invalid number.")


def main():
    expenses = load_expenses()
    actions = {"1": add_expense, "2": view_expenses,
               "3": show_summary, "4": delete_expense}
    while True:
        print("\n===== Student Expense Tracker =====")
        print("1. Add  2. View  3. Monthly Summary  4. Delete  5. Exit")
        choice = input("Choice: ").strip()
        if choice == "5":
            print("Bye!")
            break
        if choice in actions:
            actions[choice](expenses)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
