students = {
    "student1": {
        "name": "John",
        "grade": 85
    },
    "student2": {
        "name": "Peter",
        "grade": 72
    },
    "student3": {
        "name": "Mary",
        "grade": 95
    }
}

print(students["student1"]["name"])

contact = {
    "koos" : 12345678 ,
    "beppie": 87654321
}

#print(contact.get("koos"))

# if contact.get("beppie"):
#      print("Contact exist")
# else:
#      print("It does not exist")


print(contact.get("beppie"))
contact.update({"beppie" : 00000000})
print(contact.get("beppie"))

#contact.pop("beppie")

for key in contact.keys():
    print(key)

for value in contact.values():
    print(value)

for key,value in contact.items():
    print(key,value)

#print(contact)
