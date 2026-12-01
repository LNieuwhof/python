"""
Student Grade Manager

Difficulty: 4/10
- Add students and grades.
- Display all students.
- Calculate average grades.
- Find highest grade.
- Sort students.
"""

student = [ 
    "Beppie",
    "roos"
]
grades = [ 78,60]

for item,grade in student,grades:
    print(item, grade)
    
num = len(student)
print(num)

print(student[num-1].upper(),grades[num-1])

#print(student,grades)