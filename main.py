
import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    try:
        with open(FILE, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Save expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Load expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Add expense
def add_expense():
    print("\n--- Add Expense ---")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date!")
        return

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative!")
            return

    except ValueError:
        print("Enter a valid amount!")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    save_expense(expense)
    print("Expense saved successfully!")


# View all expenses
def view_expenses(rows=None):
    if rows is None:
        rows = load_expenses()

    print("\n--- All Expenses ---")

    if not rows:
        print("No expenses found!")
        return

    print("-" * 65)
    print(f"{'Date':<12} {'Category':<12} {'Description':<20} {'Amount':>10}")
    print("-" * 65)

    for expense in rows:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<12} "
            f"{expense['description']:<20} "
            f"{float(expense['amount']):>10.2f}"
        )

    print("-" * 65)


# Filter expenses
def filter_expenses():
    rows = load_expenses()

    print("\n1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ").strip()

        filtered = [
            r for r in rows
            if r["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format!")
            return

        filtered = [
            r for r in rows
            if r["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    view_expenses(filtered)


# Expense summary
def expense_summary():
    rows = load_expenses()

    if not rows:
        print("No expenses available!")
        return

    totals = defaultdict(float)

    for expense in rows:
        totals[expense["category"]] += float(expense["amount"])

    print("\n--- Category Summary ---")

    grand_total = 0

    for category, amount in totals.items():
        print(f"{category}: Rs. {amount:.2f}")
        grand_total += amount

    biggest = max(rows, key=lambda r: float(r["amount"]))

    print("\nGrand Total: Rs.", round(grand_total, 2))
    print("Biggest Expense:")
    print(biggest["description"], "-", biggest["amount"])


# Main menu
def main():
    create_file()

    while True:
        print("\n================================")
        print("   PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


# Start program
if __name__ == "__main__":
    main()
