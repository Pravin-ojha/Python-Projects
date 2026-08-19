expenses = []

while True:
    print("\n=== Welcome to the Expense Tracker ===\n")
    print("1. Add Expense")
    print("2. View All Expense")
    print("3. Search Expense")
    print("4. Calculate Total Expense")
    print("5. Filter by Category")
    print("6. Delete Expense")
    print("7. Exit\n")

    try:
        choice = int(input("Enter your choice : "))
    except ValueError:
        print("Invalid choice! Please select 1 - 7")
        continue


        
#1
#add expense detail
    if choice == 1:
        try:
            expId = int(input("Enter Expense ID : "))
        except ValueError:
            print("Invalid ID.")
            continue

        if expId <= 0:
            print("Expense ID must be more than 0")
            continue 

        idExist = False
        for exp in expenses:
            if exp['id'] == expId:
                idExist = True
                break
        if idExist:
            print("Expense ID already exists.")
            continue

        expTitle = (input("Enter Expense Title : ")).strip()
        if not expTitle:
            print("Expense Title cannot be empty")
            continue

        expCategory = (input("Enter Expense Category : ")).strip()
        if not expCategory:
            print("Expense Category cannot be empty")
            continue
        try:
            expAmount = float(input("Enter Expense Amount : "))
            if expAmount <= 0:
                print("Expense amount must be greater than 0.")
                continue
        except ValueError:
            print("Invalid Amount.")
            continue
        expDate = input("Enter Expense Date : ")

        exp = {
            "id" : expId,
            "title" : expTitle,
            "category" : expCategory,
            "amount" : expAmount,
            "date" : expDate
        }

        expenses.append(exp)
        print("Expense added Successfully!")



#2
#view expense detail
    elif choice == 2:
        if len(expenses) == 0:
            print("No Expense Data Found!!!")
        else:
            print("=== Expense Detail List ===")
            for exp in expenses:
                print(f"Id : {exp['id']}")
                print(f"Title : {exp['title']}")
                print(f"Category : {exp['category']}")
                print(f"Amount : Rs.{exp['amount']:.2f}")
                print(f"Date : {exp['date']}")
                print("---------------------------\n")



#3
#search expense
    elif choice == 3:
        try:
            searchId = int(input("Enter expense ID : "))
        except ValueError:
            print("Please enter a valid ID value.")
            continue

        found = False
        for exp in expenses:
            if exp['id'] == searchId:
                print("Expense data found !")
                print(f"ID : {exp['id']}")
                print(f"Title : {exp['title']}")
                print(f"Category : {exp['category']}")
                print(f"Amount : {exp['amount']}")
                print(f"Date : {exp['date']}")
                print("----------------------------\n")
                found = True
                break
        if not found :
            print("No, Expense detail found.")



#4
#calculate total expenses
    elif choice == 4:
        if len(expenses) == 0:
            print("NO, Expense detail found!")
        else:
            totalAmount = 0
            for exp in expenses:
                totalAmount = totalAmount + exp['amount']

            print(f"The total expenses are : {totalAmount}")



#5
#filter by category
    elif choice == 5:
        if not expenses:
            print("No expense data found !")
        else:
            searchCategory = input("Enter search Category : ")
            found = False
            print(f"\n=== {searchCategory} Expenses ===")
            for exp in expenses:
                if exp['category'].lower() == searchCategory.lower():
                    print(f"Id : {exp['id']}")
                    print(f"Title : {exp['title']}")
                    print(f"Amount : {exp['amount']}")
                    print(f"Date : {exp['date']}")
                    found = True
            if not found:
                print("No expence found in this category")



#6
#delete expense data
    elif choice == 6:
        if not expenses:
            print("There is no any expense data available.")
        else:
            try:
                searchId = int(input("Enter expense ID : "))
            except ValueError:
                print("Please enter a valid ID value.")
                continue
            found = False
            for exp in expenses:
                if exp['id'] == searchId:
                    expenses.remove(exp)
                    found = True
                    break
            if not found:
                print("No expense detail found")

#7
#exit
    elif choice == 7:
        print("Thank you for using Expense Tracker...!")
        break

    else:
        print("Select choice value between 1 - 7")