''''Expense Tracker

Difficulty: 5/10
- Add expenses.
- Search expenses.
- Calculate total spending.
- Find largest expense.
- Delete expenses.
- Save and load JSON.'''

import json

with open('aexpenses.json', 'r') as file:
    aexpenses = json.load(file)


while True:

    selection = int(input("1.Add 2.Search 3.Calculate 4.Largest 5.Delete 0.EXIT "))

    if selection == 1 :
        n1 = input("Enter a name: ")
        n2 = input("Enter a Price: ")
        n3 = bool(input("In Stock: "))
        
        aexpenses.append({     
            "name": n1,
            "price": n2,
            "in_stock": n3
     }) 
        
    elif selection == 2 :
        cont = input("Type contact to search for :")
        for expense in aexpenses:
            if cont in expense["name"].lower(): print("Found:", expense)
    elif selection == 3 :
        total = 0
        for expense in aexpenses:
            total += expense["price"]

        print("Total:", total)
    elif selection == 4 :

        print(max(expense["price"] for expense in aexpenses))

    elif selection == 5 :
        n1 = input("Enter name to delete")
        aexpenses.pop(n1)
    elif selection <= 0 or selection > 5:
        break


#records = len(aexpenses)


print(aexpenses)