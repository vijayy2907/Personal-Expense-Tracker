
# ==========================================
# PERSONAL EXPENSE TRACKER
# ==========================================

import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


# ==========================================
# CREATE CSV FILE IF NOT EXISTS
# ==========================================

def create_file():

    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            pass

    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# ==========================================
# LOAD EXPENSES
# ==========================================


def load_expenses():

    create_file()

    try:
        with open(FILE, "r", newline="", encoding="utf-8-sig") as f:

            reader = csv.DictReader(f)

            if not reader.fieldnames:
                return []

            # Clean column names
            reader.fieldnames = [
                name.strip().lower()
                for name in reader.fieldnames
            ]

            expenses = []

            for row in reader:
                cleaned_row = {
                    key.strip().lower(): value.strip()
                    for key, value in row.items()
                    if key is not None and value is not None
                }

                expenses.append(cleaned_row)

            return expenses

    except FileNotFoundError:
        return []



# ==========================================
# SAVE EXPENSE
# ==========================================

def save_expense(row):

    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# ==========================================
# ADD EXPENSE
# ==========================================

def add_expense():

    print("\n========== ADD EXPENSE ==========")

    date_input = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date_input, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": date_input,
        "category": category.title(),
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# ==========================================
# VIEW ALL EXPENSES
# ==========================================

def view_expenses(rows=None):

    if rows is None:
        rows = load_expenses()

    print("\n========== ALL EXPENSES ==========")

    if not rows:
        print("No expenses found!")
        return

    print("-" * 70)
    print(f"{'Date':<15}{'Category':<15}{'Description':<25}{'Amount':>12}")
    print("-" * 70)

    for expense in rows:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<25}"
            f"{float(expense['amount']):>12.2f}"
        )

    print("-" * 70)


# ==========================================
# FILTER EXPENSES
# ==========================================

def filter_expenses():

    rows = load_expenses()

    print("\n========== FILTER EXPENSES ==========")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    if choice == "1":

        category = input("Enter category: ").strip().lower()

        filtered = [
            r for r in rows
            if r["category"].lower() == category
        ]

    elif choice == "2":

        month = input("Enter month (YYYY-MM): ")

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


# ==========================================
# EXPENSE SUMMARY
# ==========================================

def expense_summary():

    rows = load_expenses()

    if not rows:
        print("\nNo expenses available for summary.")
        return

    totals = defaultdict(float)

    grand_total = 0

    biggest_expense = max(
        rows, key=lambda r: float(r["amount"])
    )

    for expense in rows:

        amount = float(expense["amount"])

        totals[expense["category"]] += amount
        grand_total += amount

    print("\n========== EXPENSE SUMMARY ==========")

    print("\nCategory-wise Spending:")
    print("-" * 35)

    for category, total in sorted(totals.items()):
        print(f"{category:<20} Rs. {total:.2f}")

    print("-" * 35)

    print(f"Grand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense:")
    print("Description:", biggest_expense["description"])
    print("Category:", biggest_expense["category"])
    print("Amount: Rs.", biggest_expense["amount"])


# ==========================================
# MAIN MENU
# ==========================================

def main():

    create_file()

    while True:

        print("\n===================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("===================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")
        print("===================================")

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
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


# START PROGRAM
if __name__ == "__main__":
    main()
