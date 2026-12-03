
start = [10,20,30,40,50,60,10,20,30,40,100]


numbers = sorted(set([x for x in start if x != 100 and x != 60]))


num1 , num2, num3, num4, num5 = numbers


print(num4)


doublenum = [x * 2 for x in numbers if x != 50]

print("x*2",doublenum)

