"""
. Shopping List

Difficulty: 3/10
- Add items.
- Display items.
- Search for an item.
- Delete an item.
- Count total items.
"""
shop = [
    {"name": "Food", "amount": 1 },
    {"name": "Fuel", "amount": 2 }
]

menu_select = 0


while True:

    print("")
    print("====================")
    print("   Shopping List    ")
    print("====================")
    print(" 1. Add items")
    print(" 2. Display items")
    print(" 3. Search for an item")
    print(" 4. Delete an item")
    print(" 5. Count total items")
    print(" 6. Exit")
    print("=====================")
    print("")


    menu_select = int(input("Select from the above .. "))
    if menu_select == 1 :
            n1 = input("Please add article to shopping list : ")
            n2 = input("Please add amount for articles : ")
            shop.extend([ 
                { "name": n1, "amount": n2}
            ])
        
    elif menu_select == 2 :

            for item in shop:
                for key, value in item.items():
                    print(key, value)
                print("----------------")

    elif menu_select == 3 :
        search = input("Search item: ").lower()

        for item in shop:
            if search in item["name"].lower():
                print("Found:", item)
    elif menu_select == 4 :

        search = input("Delete item: ").lower()

        for item in shop:
            if search == item["name"].lower():
                shop.remove(item)
                print("Item successfully deleted!")
                break
        else:
            print("Item not found!")

         
    elif menu_select == 5 :
          print(len(shop))
    elif menu_select == 6 :
          break
