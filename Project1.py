

expenses = [
    {"name": "Food", "amount": 45.50, "category": "Food"},
    {"name": "Fuel", "amount": 70.00, "category": "Transport"},
    {"name": "Internet", "amount": 40.00, "category": "Bills"},
    {"name": "Shopping", "amount": 85.00, "category": "Shopping"}
]


# for name, amount, category in [expense.values() for expense in expenses]:
#     print(name, amount, category)
def pause():
    print("")
    input("Enter to Continue")

def showe():
    for name, amount, category in [expense.values() for expense in expenses]:
        print(name, amount, category)

def add(name, amount, category):
        expenses.append({
            "name": name,
            "amount": amount,
            "category": category
        })


def menu():
    print("")
    print("=" * 30)
    print("       EXPENSE TRACKER")
    print("=" * 30)
    print("")
    print("1. Add expense")
    print("2. Show all expenses" )
    print("3. Calculate total")
    print("4. Search by category")
    print("5. Show largest expense")
    print("6. Delete expense")
    print("7. Exit")
    print("")


menu()


#mselect = int(input("Choose an option (1-7): "))

while True:
    #if mselect < 1 or mselect > 7:
       # print("Wrong selection. Please choose between 1 and 7.")
    menu()
    print("")
    mselect = int(input("Choose an option (1-7): "))

    
    if mselect == 1:
        print("")
        print("Add expense")
        print("===========")

        n1 = input("Enter Asset: ")
        n2 = input("Enter amount: ")
        n3 = input("Enter Category: ")

        if n2.isdigit():
             n2 == n2
        else:
             n2 = 0.0


        add(n1,n2,n3)

        #for name, amount, category in [expense.values() for expense in expenses]:
         #   print(name, amount, category)
        pause()    
    
    elif mselect == 2:
        print("")
        print("View expenses")
        print("=============")
        print("")
        for name, amount, category in [expense.values() for expense in expenses]:
            print(name, amount, category)
        pause()

    elif mselect == 3:
        print("")
        print("Calculate total")
        print("===============")
        print("")
        total = 0
        for name, amount, category in [expense.values() for expense in expenses]:
            #print(name, amount, category)
            total += float(amount)
        print("Total Calculated:", total)

        pause()

    elif mselect == 4:
        print("")
        print("Search by category")
        print("==================")
        print("")
        cat = input("Enter Catecory: ")
        for name, amount, category in [expense.values() for expense in expenses]:
            #print(name, amount, category)
            if cat == category:
                print(name, amount, category)

            pause()

    elif mselect == 5:
        print("")
        print("Show largest expense")
        print("====================")
        print("")

        largest = max(expenses, key=lambda x: float(x["amount"]))

        print(f"Largest expense: {largest['name']}")    
        print(f"Amount: {float(largest['amount']):.2f}")

        
        #for name, amount, category in [expense.values() for expense in expenses]:
            #print(name, amount, category)

        pause()



    elif mselect == 6:
        print("")
        print("Delete expense")
        print("================")

        search = input("Enter expense name to delete: ").lower()

        found = False

        for expense in expenses:
            if expense["name"].lower() == search:
                expenses.remove(expense)
                print(f"{expense['name']} successfully deleted.")
                found = True
                break

        if not found:
            print("Expense not found.")

        pause()

    elif mselect == 7:
        print("Exit")
        break
else:
    print("Wrong selection")

