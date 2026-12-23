# Personal Expense Tracker

## Project Overview

Personal Expense Tracker is a menu-driven Python application designed to help users record, manage, filter, and analyze their daily expenses.

The application stores expense information in a CSV file, making it possible to access previously saved records even after restarting the program.

It provides category-wise spending totals, monthly filtering, and overall expense summaries.

## Features

### 1. Add Expense

- Add expense date, category, description, and amount.
- Validates dates using the YYYY-MM-DD format.
- Checks whether the entered amount is a valid positive number.
- Saves expense details automatically in a CSV file.

### 2. View All Expenses

- Displays all recorded expenses.
- Shows date, category, description, and amount.
- Presents expense records in a readable table.

### 3. Filter Expenses

- Filter expenses by category.
- Filter expenses by month using YYYY-MM format.
- Displays only matching expense records.

### 4. Expense Summary

- Calculates total spending for each category.
- Displays the grand total of all expenses.
- Identifies the biggest single expense.

### 5. CSV Data Storage

- Uses Python's CSV module for reading and writing.
- Automatically creates the CSV file if it does not exist.
- Preserves expense records after restarting the application.

## Technologies Used

- Python 3.10+
- CSV Module
- Datetime Module
- Collections Module
- VS Code

## Project Structure

```text
Personal-Expense-Tracker/
│
├── main.py
├── expenses.csv
├── README.md
│
└── screenshots
```

## CSV File Format

Expense details are stored in `expenses.csv` using the following columns:

| Date       | Category | Description | Amount |
| ---------- | -------- | ----------- | -----: |
| 2026-10-01 | Food     | Breakfast   |  80.00 |
| 2026-10-02 | Travel   | Bus Ticket  |  40.00 |
| 2026-10-03 | Study    | Notebook    | 120.00 |
| 2026-10-05 | Food     | Lunch       | 150.00 |

## Screenshots

### 1. Add Expense

### 2. View All Expenses

### 3. Filter Expenses

### 4. Expense Summary

## How to Run the Project

1. Install Python 3.10 or newer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the integrated terminal.
5. Execute the following command:

```bash
py main.py
```

6. Select an option from the menu.

## Application Menu

```text
===================================
       PERSONAL EXPENSE TRACKER
===================================
1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Quit
===================================
```

## Concepts Learned

- Reading and writing CSV files using Python.
- Using `csv.DictReader` and `csv.DictWriter`.
- Validating dates with the datetime module.
- Handling invalid inputs using exception handling.
- Grouping expenses using dictionaries.
- Calculating category-wise totals.
- Finding the biggest expense.
- Building menu-driven Python applications.
- Maintaining records using file storage.

## Problem Fixed

During development, a CSV column-name mismatch caused a `KeyError` when displaying saved expenses.

I fixed this issue by standardizing CSV column names before processing the records.

I also used `newline=""` while opening CSV files to prevent unwanted blank lines on Windows.

## Conclusion

This project helped me gain practical experience in Python programming, CSV file handling, data validation, and expense analysis.

It demonstrates how Python can be used to build a simple application for managing and analyzing everyday expenses.

## Author

Personal Expense Tracker - Python Mini Project
