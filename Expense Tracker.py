"""Expense Tracker"""
print(__doc__)

# storing all expenses in dictionary
Expenses={

}
while True:
    # Display the available options to the user
    option=["Add Expense","View Expense","Exit"]
    for a,b in enumerate(option, start=1):
        print(f"{a}.{b}")

    # Ask the user to select an option
    choice=int(input("Enter Your Choice (1-3):"))

    # Add a new expense
    if choice==1:
        expense_name=input("Enter Expense name:")
        expense_amount=int(input("Enter expense amount:"))

        # Check if the expense name already exists
        if expense_name in Expenses:
            Expenses[expense_name].append(expense_amount)
        # Create a new expense with its first amount
        else:
            Expenses[expense_name]=[expense_amount]
        print("Expense Added Successfuly")

    # View all saved expenses
    elif choice==2:
        for i,j in Expenses.items():
            for amount in j:
                print(f" Expense Name : {i} | Expense amount : {amount}")

    # Exit the program
    elif choice==3:
        total=0
        for i,j in Expenses.items():
            for amount in j:
                total+=amount
        print(f"Your Total Expense is {total}")
        print("Exiting, Good Bye!")
        break

    else:
        print("Invalid Choice, Choose number (1-3)")