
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




# for item in car:
#      for key, value in item.items():
#             print(key, value)

