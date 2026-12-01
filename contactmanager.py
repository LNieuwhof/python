"""
Contact Manager

Difficulty: 4/10
- Store names and telephone numbers.
- Add contacts.
- Search contacts.
- Update contacts.
- Delete contacts.
Use dictionaries.
"""

contact = {
    "koos" : 12345678 ,
    "beppie": 87654321
}


while True:

    action = int(input("1. List 2. Add 3. Search 4. Update 5. Delete  0. Exit "))

    if action == 1:
        print(contact)
    elif action == 2:
        n1 = input("Please enter name: ")
        n2 = int(input("Please enter number: "))
        contact.update({n1 : n2})
    elif action == 3:
        #
        cont = input("Type contact to search for :")
        if contact.get(cont):
           print("Number is:", contact.get(cont))
        else:
           print("It does not exist")
    elif action == 4:
        n1 = input("Please enter name to update :")
        n2 = int(input(" Please enter number :"))
        contact.update({n1: n2})
    elif action == 5:
        #
        n1 = input("Enter name to delete")
        contact.pop(n1)
        #
    elif action == 0:
        break

#contact.update({"puppet" : 00000000})
print(contact)

#print(contact.get("koos"))

# if contact.get("beppie"):
#      print("Contact exist")
# else:
#      print("It does not exist")


# print(contact.get("beppie"))
# contact.update({"beppie" : 00000000})
# print(contact.get("beppie"))

# #contact.pop("beppie")

# for key in contact.keys():
#     print(key)

# for value in contact.values():
#     print(value)

# for key,value in contact.items():
#     print(key,value)

#print(contact)