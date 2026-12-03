import getpass
import mysql.connector

def menu(n):
    print("\nExpense Tracker Menu:")
    for index in range(len(n)):
        print(f"{index + 1}. {n[index]}")
    return "Please select an option from the menu above."

def expense(exp):
    return f"\nExpense recorded: Amount: {exp[0]}, Category: {exp[1]}, Note: {exp[2]}"

n = ["Add Expense", "View Expenses", "Calculate Total", "Exit"]
expenses = []

# Establish connection to MySQL database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password= getpass.getpass("enter password: "),
    database="expense_tracker_db"
)

cursor= connection.cursor()

while True:
    try:
        print(menu(n)) #To show menu
        choice = int (input("\nEnter your choice (1-4): "))
        
        if choice == 1:#To Add Expense
            while True:
                try:
                    amount = float(input("\nEnter the expense amount: "))
                    break
                except ValueError:
                    print("\nPlease enter a valid amount.")
            category = input("Enter the expense category: ")
            note = input("Enter a note for the expense (optional): ")
            note_value = note if note else None 

            #SQL Commands
            sql = "INSERT INTO EXPENSES(AMOUNT, CATEGORY, NOTE) VALUES(%s, %s, %s)"
            cursor.execute(sql, (amount, category, note_value))
            connection.commit()

            exp = [amount, category, note]
            print(expense(exp))
            expenses.append(exp)# To Add expense into expenses.
        elif choice == 2:# To View Expenses
            cursor.execute("SELECT * FROM EXPENSES")
            rows = cursor.fetchall()

            if not rows:
                print("\n Sorry, there are no expenses.")
            else:
                for number, row in enumerate(rows, start = 1):
                    note_display = "No note" if row[3] in (None, "") else row[3]
                    print(f" {number}. Amount: {row[1]} | Category: {row[2]} | Note: {note_display} | Date: {row[4]}")
        elif choice == 3:
            cursor.execute("SELECT SUM(AMOUNT) FROM EXPENSES")
            total = cursor.fetchall()[0][0]
            total = total if total is not None else 0
            print(f"\nTotal of your Expenses :{total}")
                
        elif choice == 4:
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
    except ValueError:
        print("\nInvalid input. Please enter a number between 1 and 4.")


cursor.close()
connection.close()


