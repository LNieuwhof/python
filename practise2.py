numbers = [15, 8, 25, 4, 12, 30, 7]

print(numbers)

print("Print amount numbers: ", len(numbers) )
numbers.append(50)
numbers.remove(8)
numbers.sort()
print(max(numbers))
print(min(numbers))

print(numbers)

cal = 0

for n in numbers:
    cal += n


print("Total calculated", cal)