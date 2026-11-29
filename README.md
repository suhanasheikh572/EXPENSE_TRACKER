# EXPENSE_TRACKER

# Expense Tracker (Python)

A simple command-line expense tracker built in Python. Add your expenses, view them, and see your total spending.

## Features
- Add an expense with an amount, a category, and an optional note
- Checks the amount and asks again if it is not a number
- View all expenses in a numbered list
- Calculate the total of all expenses
- Menu keeps running until you choose Exit, and handles invalid choices

## How to Run
1. Install Python 3
2. Download `expense_tracker.py`
3. Open a terminal in the same folder and run `python expense_tracker.py`

## Example Output
```text
1. Amount: 12000.0 | Category: Food | Note:
2. Amount: 3000.0 | Category: Games | Note: Love it!
3. Amount: 400000.0 | Category: Travel | Note: One more to travel.

Total of your Expenses is :415000.0
```

## Concepts Used
Functions, lists, `while` and `for` loops, `enumerate()`, `if / elif / else`, `try / except` (ValueError), f-strings, user input

## Future Improvements
- Save expenses to a CSV file so data stays after closing
- Store expenses in a MySQL database
- Reject negative amounts

## Author
Suhana, BCA student learning Python
