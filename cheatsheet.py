# Get
car.get("brand")

# Keys
car.keys()

# Values
car.values()

# Items
car.items()

# Update
car.update({"year": 2025})

# Pop
car.pop("price")

# Popitem
car.popitem()

# Copy
new_car = car.copy()

# Setdefault
car.setdefault("colour", "Black")

# Clear
car.clear()

# Fromkeys
new_dict = dict.fromkeys(["name", "age"], None)

''' Thsi is a test for i need to get this dictionary under my shoulder'''

car = [
    {"name" : "ford", "price" : 23 },
    {"name" : "Mazda", "price" : 78 }
]

search = "ISUZU"
new_car = { }

car.extend([ 
                { "name": "ISUZU", "amount": 20000}
            ])

car.append({"name": "Koos"})

for items in car:
      print(items.get("name"))
      print(items.keys())
