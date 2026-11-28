expenses = [
    {"name": "Food", "amount": 45.50, "category": "Food"},
    {"name": "Fuel", "amount": 70.00, "category": "Transport"},
    {"name": "Internet", "amount": 40.00, "category": "Bills"},
    {"name": "Shopping", "amount": 85.00, "category": "Shopping"}
]
for name, amount, category in [expense.values() for expense in expenses]:
    print(name, amount, category)

    def add(name, amount, category):
        expenses.append({
            "name": name,
            "amount": amount,
            "category": category
        })

n1 = input("Enter Asset: ")
n2 = input("Enter amount: ")
n3 = input("Enter Category: ")

if n2.isdigit():
    n2 == n2
else:
    n2 = 0
    

add(n1,n2,n3)
for name, amount, category in [expense.values() for expense in expenses]:
    print(name, amount, category)