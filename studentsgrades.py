''' Student Grade Manager

Difficulty: 4/10
- Add students and grades.
- Display all students.
- Calculate average grades.
- Find highest grade.
- Sort students. '''

student = { 
            "koos" : 76 ,
            "Beppie" : 90
}

total = 0 

while True:

    invoer = int(input(" 1.List 2.Add 3.Calculate 4.Highest 5.Sort 0.Exit : "))

    if invoer == 0 or invoer > 5:
        break
    elif invoer == 1:
        print(student)
    elif invoer == 2:
        n1 = input("Please enter name: ")
        n2 = int(input("Please enter number: "))
        student.update({n1 : n2})
    elif invoer == 3:
         for value in student.values():
            total += value
         print(total)
    elif invoer == 4:
        print(max(student))
    elif invoer == 5:
        print(dict(sorted(student.items())))


#print(student)