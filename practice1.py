
fruit = ['Apple', 'Orange', 'Mango', 'Pear', 'Grapes']

fruit.append("Pineapple")

for f in fruit:
    print(f)

print("#" * 10)

fruit.remove("Mango")

for f in fruit:
    print(f)

print("Number of fruits:", len(fruit))

l = 0
for f in fruit:
    l += 1
    if l == 2:
        print(f)

print(fruit[1])

for f in fruit:
    print(f.upper())