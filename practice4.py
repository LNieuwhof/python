expenses = [45, 120, 35, 250, 80, 15, 300, 65]

# our tasks:
# 1. Ask the user to enter an expense to search for.
# 2. Check whether it exists.
# 3. Print Expense found if it exists.
# 4. Print Expense not found if it doesn't.
# 5. Keep asking until the user enters 0.
# 6. Count how many times the user has searched.
# Bonus: Display all expenses greater than the searched amount.
info = 0

while True:
    print("")
    info = input("Please enter search: ")

    if info.isdigit():
        info = int(info)
    else:
        print("Please enter numbers only!")
        continue

    if info == 0:
        break

            
    for e in expenses:
        if e == info:
            print("Got it")
        

     # check if search exist - bit dumb

    for e in expenses:
        if e == info:
           print("Thanks it is here")