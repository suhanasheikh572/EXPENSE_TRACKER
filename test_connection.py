import getpass

import mysql.connector

# Establish connection to MySQL database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password= getpass.getpass("enter passwoord: "),
    database="expense_tracker_db"
)

print("Connection to MySQL database established successfully.")

cursor= connection.cursor()
cursor.execute("SELECT * FROM EXPENSES")
rows = cursor.fetchall()

for number, row in enumerate(rows, start = 1):
    if row[3] == None or row[3] == "":
            print("No note")
            print(f" {number}. Amount: {row[1]} | Category: {row[2]} | Note: {row[3]} | Date: {row[4]}")

    


cursor.close()
connection.close()


