from flask import Flask, render_template, request, redirect, url_for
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


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    expenses = load_expenses()

    # Form submit hua (POST)
    if request.method == "POST":
        amount = request.form.get("amount")
        category = request.form.get("category") or "Other"
        description = request.form.get("description") or ""

        # Amount validate
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            return redirect(url_for("index"))

        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        expense_id = len(expenses) + 1

        expense = {
            "id": expense_id,
            "amount": amount,
            "category": category,
            "description": description,
            "date": date_str,
        }

        expenses.append(expense)
        save_expenses(expenses)

        return redirect(url_for("index"))

    # GET request – page dikhani hai
    summary = {}
    total = 0

    for exp in expenses:
        cat = exp.get("category", "Other")
        amt = exp.get("amount", 0)
        total += amt
        summary[cat] = summary.get(cat, 0) + amt

    return render_template("index.html", expenses=expenses, summary=summary, total=total)


if __name__ == "__main__":
    app.run(debug=True)