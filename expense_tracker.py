def menu(n):
    print("\nExpense Tracker Menu:")
    for index in range(len(n)):
        print(f"{index + 1}. {n[index]}")
    return "Please select an option from the menu above."

def expense(exp):
    return f"\nExpense recorded: Amount: {exp[0]}, Category: {exp[1]}, Note: {exp[2]}"

n = ["Add Expense", "View Expenses", "Calculate Total", "Exit"]
expenses = []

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
            exp = [amount, category, note]
            print(expense(exp))
            expenses.append(exp)# To Add expense into expenses.
        elif choice == 2:# To View Expenses
            if expenses == []:
                print("Sorry, There are no expenses here yet.\n")
            else:
                for idx, show in enumerate(expenses, start = 1):
                    print(f" {idx}. Amount: {show[0]} | Category: {show[1]} | Note: {show[2]}")
        elif choice == 3:
            if expenses == []:
                print("Sorry, There are no expenses yet.\n")
            else:
                total = 0
                for show in expenses:
                    total += show[0]
                print(f"\nTotal of your Expenses is :{total}\n")
        elif choice == 4:
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
    except ValueError:
        print("\nInvalid input. Please enter a number between 1 and 4.")