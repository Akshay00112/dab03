
# # budget tracker program
# # list to store all the expenses each expenses will be stored as a dictionary
expenses = []        # global variable

# # function 1 --> add an expense

def add_expenses():
    # get the expense details from users
    category = input("Enter expense category: ")
    amount = float(input("Enter expense amount: "))

    # check wheather the entered nummber is valid?
    if amount <= 0:
        print("Amount should be greater than zero")
    else:
        expense = {"category": category, "amount": amount}
        # add the dictionary to the expenses list
        expenses.append(expense)
        print("Expense added successfully")

# # function 2 --> view all expense

def view_expense():
    # check wheather expenses list is empty
    if len(expenses) == 0:
        print("No expenses available")
    else:
        print("\n---------- Expense List ----------")
        # loop through the expenses list using index
        for i in range(len(expenses)):
            print(i+1, "Category:", expenses[i]["category"],
                  "Amount:", expenses[i]["amount"])

# # function 3 --> calculate total expense

def calculate_expenses():
    # set total amount as zero
    total_amount = 0

    for expense in expenses:
        total_amount += expense["amount"]      # 0 = 0 + 500     # 500 = 500 + 1200

    print("\nTotal Expense:", total_amount)
    return total_amount

# # function  4 --> check budget

def check_budget(budget):
    total_amount = calculate_expenses()
    remaining = budget - total_amount

    print("Total Budget:", budget)

    if remaining > 0:
        print("Remaining Budget:", remaining)
        print("Good! You are within the budget")

    elif remaining == 0:
        print("Your entire budget is used")

    else:
        print("Your budget is exceeded")
        print("Exceeded Amount:", abs(remaining))

# # function 5 --> delete an expense

def delete_expenses():
    if len(expenses) == 0:
        print("No expenses available to delete")
    else:
        view_expense()

        number = int(input("Enter expense number to delete: "))

        if number >= 1 and number <= len(expenses):
            deleted_item = expenses.pop(number-1)
            print("Deleted Item:", deleted_item["category"])
            print("Deleted successfully")
        else:
            print("Invalid Expense Number")

# # main program
print("\n---------- Welcome To Expense Tracker ----------")

budget = float(input("Enter your Budget: "))

while True:

    print("\n---------- Menu ----------")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Calculate Total Expense")
    print("4. Check Budget")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_expenses()

    elif choice == "2":
        view_expense()

    elif choice == "3":
        calculate_expenses()

    elif choice == "4":
        check_budget(budget)

    elif choice == "5":
        delete_expenses()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Number! Please enter a valid number")