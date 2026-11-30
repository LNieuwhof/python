
''' Thsi is a test for i need to get this dictionary under my shoulder'''

car = [
    {"name" : "ford", "price" : 23 },
    {"name" : "Mazda", "price" : 78 }
]

search = "ISUZU"

car.extend([ 
                { "name": "ISUZU", "amount": 20000}
            ])


for item in car:
      #print(items.get("name"))
      #print(items.values())
     for key,value in item.items():

        if value == "ford":
         item.update({"name": "Beppie"})
         car.append({"name": "Koos"})
         print("--->",item)
      
        print(item.get("name"))


# for item in car:
#      for key, value in item.items():
#             print(key, value)

