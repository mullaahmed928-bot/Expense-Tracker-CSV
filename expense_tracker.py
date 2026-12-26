
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# Load expenses from CSV file
def load_expenses():
    expenses = []

    if not os.path.exists(FILE_NAME):
        return expenses

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expenses.append(row)

    return expenses


# Save expenses to CSV file
def save_expense(date, category, amount, note):
    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(["date", "category", "amount", "note"])

        writer.writerow([date, category, amount, note])

# Get a valid date from the user
def get_valid_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")


# Get a valid positive amount
def get_valid_amount():
    while True:
        amount = input("Enter amount: ").strip()

        try:
            value = float(amount)

            if not (value > 0 and value < float("inf")):
                print("Amount must be a positive number.")
                continue

            return value

        except ValueError:
            print("Invalid amount. Please enter a number.")


# Add a new expense
def add_expense():
    print("\n=== Add New Expense ===")

    date = get_valid_date()

    while True:
        category = input("Enter category: ").strip()

        if category:
            break

        print("Category cannot be empty.")

    amount = get_valid_amount()

    note = input("Enter note: ").strip()

    save_expense(date, category, amount, note)

    print("Expense added successfully!")

# Show total expenses by category
def show_category_totals(expenses):
    print("\n=== Spending by Category ===")

    if not expenses:
        print("No expenses found.")
        return

    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    for category, total in totals.items():
        print("{}: {:.2f}".format(category, total))


# Show total expenses by month
def show_monthly_totals(expenses):
    print("\n=== Spending by Month ===")

    if not expenses:
        print("No expenses found.")
        return

    totals = {}

    for expense in expenses:
        date = datetime.strptime(
            expense["date"], "%Y-%m-%d"
        )

        month = date.strftime("%Y-%m")
        amount = float(expense["amount"])

        if month in totals:
            totals[month] += amount
        else:
            totals[month] = amount

    for month, total in sorted(totals.items()):
        print("{}: {:.2f}".format(month, total))

# Import expenses from another CSV file
def import_expenses():
    print("\n=== Import Expenses from CSV ===")

    filename = input("Enter CSV file name: ").strip()

    if not filename:
        print("File name cannot be empty.")
        return

    if not os.path.isfile(filename):
        print("File not found.")
        return

    imported = 0
    skipped = 0

    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required_columns = {"date", "category", "amount", "note"}

            if not reader.fieldnames or not required_columns.issubset(
                set(reader.fieldnames)
            ):
                print("Invalid CSV headers. Required: date, category, amount, note.")
                return

            for row_number, row in enumerate(reader, start=2):
                try:
                    date = (row.get("date") or "").strip()
                    category = (row.get("category") or "").strip()
                    amount_text = (row.get("amount") or "").strip()
                    note = (row.get("note") or "").strip()

                    datetime.strptime(date, "%Y-%m-%d")

                    if not category:
                        raise ValueError("Missing category")

                    amount = float(amount_text)

                    if not (amount > 0 and amount < float("inf")):
                        raise ValueError("Amount must be positive and finite")

                    save_expense(date, category, amount, note)
                    imported += 1

                except (ValueError, TypeError) as error:
                    skipped += 1
                    print("Row {} skipped: {}".format(row_number, error))

                except (KeyError, AttributeError) as error:
                    skipped += 1
                    print("Row {} skipped: Invalid row structure".format(row_number))

    except (OSError, csv.Error) as error:
        print("Could not read CSV file: {}".format(error))
        return

    print("\nImport completed!")
    print("Successfully imported: {}".format(imported))
    print("Rows skipped: {}".format(skipped))

# Main menu
def main():
    # Load previously saved expenses
    expenses = load_expenses()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Category Totals")
        print("4. Show Monthly Totals")
        print("5. Import Expenses from CSV")
        print("0. Exit")
        print("=====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
            expenses = load_expenses()

        elif choice == "2":
            print("\n=== All Expenses ===")

            if not expenses:
                print("No expenses found.")
            else:
                for expense in expenses:
                    print(
                        "{} | {} | {:.2f} | {}".format(
                            expense["date"],
                            expense["category"],
                            float(expense["amount"]),
                            expense["note"]
                        )
                    )

        elif choice == "3":
            show_category_totals(expenses)

        elif choice == "4":
            show_monthly_totals(expenses)

        elif choice == "5":
            import_expenses()
            expenses = load_expenses()

        elif choice == "0":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please select 0, 1, 2, 3, 4 or 5.")


# Start the program
if __name__ == "__main__":
    main()
