"""
Temperature Converter

Difficulty: 3/10
- Celsius to Fahrenheit.
- Fahrenheit to Celsius.
- Use functions.
- Validate user input.
"""

temp = 0
celsius = 0
fahrenheit = 0 
fcel = 0
cfel = 0

while True:

    print("")
    print(" ========================== ")
    print("    Temprature converter   ")
    print(" ========================== ")
    print("| 1. Celsius to Fahrenheit |")
    print("| 2. Fahrenheit to Celsius |")
    print("| 3. Exit                  |")
    print(" --------------------------")
    print("")
    temp = (int(input(" Select 1, 2, or 3 : ")))
    if temp <= 1: 
       celsius = (float(input("Add your Celsius : ")))
       fcel = (celsius * 9/5) + 32
       print("Fahrenheit",fcel)
    elif temp == 2:
        fahrenheit = (float(input("Add your Fahrenheit : ")))
        cfel = (fahrenheit - 32) * 5/9
        print("Celsuis",cfel)
    elif temp >= 3:
        print("Thank you for using the converter!")
        print("")
        break


    