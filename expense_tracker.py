import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_expenses():
    """Load expenses from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses):
    """Save expenses to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense(expenses):
    """Add a new expense."""
    try:
        amount = float(input("Amount (₹): "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    category = input("Category (Food/Travel/Bills/Other): ").strip()
    description = input("Description: ").strip()
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    expense_id = len(expenses) + 1

    expense = {
        "id": expense_id,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date_str
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!\n")


def view_expenses(expenses):
    """View all expenses."""
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n=== All Expenses ===")
    for exp in expenses:
        print(f"ID: {exp['id']}")
        print(f"  Amount : ₹{exp['amount']}")
        print(f"  Category : {exp['category']}")
        print(f"  Description : {exp['description']}")
        print(f"  Date : {exp['date']}")
        print("-" * 30)
    print()


def view_summary(expenses):
    """View total expense by category."""
    if not expenses:
        print("No expenses found.\n")
        return

    summary = {}
    total = 0

    for exp in expenses:
        cat = exp["category"]
        amt = exp["amount"]
        total += amt
        summary[cat] = summary.get(cat, 0) + amt

    print("\n=== Expense Summary by Category ===")
    for cat, amt in summary.items():
        print(f"{cat}: ₹{amt}")
    print(f"Total Expense: ₹{total}\n")


def main():
    expenses = load_expenses()

    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary by Category")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()