# Expense Tracker with CSV Files

A menu-driven Python application that helps users record, manage, and analyze daily expenses using CSV files.

## 🚀 Features

- **Add Expenses:** Record date, category, amount, and notes.
- **CSV Storage:** Save expenses permanently in a CSV file.
- **View Expenses:** Display all recorded transactions.
- **Category Summary:** Calculate total spending by category.
- **Monthly Summary:** Calculate total spending by month.
- **CSV Import:** Import expenses from external CSV files.
- **Error Handling:** Validate dates, categories, and amounts.
- **Invalid Row Detection:** Skip incorrect CSV records and report the reasons.

## 🛠️ Technologies Used

- Python 3
- CSV Module
- File Handling
- Lists and Dictionaries
- Exception Handling
- DateTime Module

## 📂 Project Structure

```text
Expense-Tracker-CSV/
│
├── expense_tracker.py
├── expenses.csv
├── sample_messy_expenses.csv
└── README.md
```

## ⚙️ Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/mullaahmed928-bot/Expense-Tracker-CSV.git
```

2. Open the project folder:

```bash
cd Expense-Tracker-CSV
```

3. Run the program:

```bash
python expense_tracker.py
```

No external Python packages are required.

## 📋 Application Menu

```text
========== EXPENSE TRACKER ==========
1. Add Expense
2. View All Expenses
3. Show Category Totals
4. Show Monthly Totals
5. Import Expenses from CSV
0. Exit
=====================================
```

## 📊 CSV Format

The application uses the following CSV structure:

```csv
date,category,amount,note
2026-12-01,Food,150,Lunch
2026-12-02,Travel,80,Bus fare
```

## 🧪 Testing CSV Import

The project includes `sample_messy_expenses.csv`, which contains valid and invalid records.

Expected import results:

- Successfully imported: 5
- Rows skipped: 4

Invalid records include incorrect dates, non-numeric amounts, negative amounts, and missing categories.

## 📸 Screenshots

Screenshots of the following features can be added to a `screenshots` folder:

1. Main application menu
2. Adding an expense
3. Category-wise spending summary
4. Monthly spending summary
5. CSV import results

## 🎯 Learning Objectives

This project demonstrates practical use of:

- Python functions
- Loops and conditional statements
- Lists and dictionaries
- File handling
- CSV reading and writing
- Input validation
- Exception handling

## 🔮 Future Improvements

- Case-insensitive category grouping
- Date-range filtering
- Duplicate import detection
- Graphical expense reports
- Automated testing

## 👨‍💻 Author

Created as a Python development practice project to strengthen programming fundamentals and understand real-world file management.

**GitHub Repository:**  
https://github.com/mullaahmed928-bot/Expense-Tracker-CSV
