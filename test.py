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

add('Car',5.75,'Transport')
for name, amount, category in [expense.values() for expense in expenses]:
    print(name, amount, category)