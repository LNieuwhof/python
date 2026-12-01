
''' This is a test for i need to get this dictionary under my shoulder'''

student = {
    "name": "Beppie",
    "surname": "Roos",
    "age": 24,
    "grade": 78
}

print(student)
print(student["name"])
print(student["age"])
print(student["grade"])

print(student.get("name"))
print(student.get("grade"))

student["city"] = "Amsterdam"
student["grade"] = 78

dictionary["new_key"] = value

del student["age"]
student.pop("grade")

print(student.keys())
print(student.values())

Returns all values. - print(student.items())


student = {
    "name": "Beppie",
    "age": 24,
    "grade": 78
}

for key in student.keys():
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)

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

print(students["student3"]["grade"])

