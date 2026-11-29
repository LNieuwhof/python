expenses = [45, 120, 35, 250, 80, 15, 300, 65]

ex2 = []

for e in expenses:
    if e >= 100:
        ex2.append(e)

print(ex2)

input("pause")

 #####################
tel = 0
average = 0

print(expenses)

for e in expenses:
    # print(e)
    tel += e

print(tel)

average = tel / len(expenses)

print(average)

print(max(expenses))
print(min(expenses))

for e in expenses:
    if e >= 100:
      print(f"Numbers above 100 {e}")


while True:
    ask = int(input("Search for a number: "))
    
    for e in expenses:
        if ask == e:
            print("Got it - ",ask)
        



