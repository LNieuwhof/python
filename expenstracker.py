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

print(aexpenses)