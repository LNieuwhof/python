
student = {
    "name": "John",
    "age": 25,
    "city": "London",
    "grade": 85
}

student["name"] = "Tom"
student["Colour"] = "Black"
student["Colour"] = "black"
student.pop("grade")
student.update({"name": "Ktom"}) 
student["name"] = "Jaja"

for key,value in student.items():
    print (key, value)

