
''' A normal Calculator '''

# Requirements:
# 1. Ask the user to enter the first number.
# 2. Ask the user to enter the second number.
# 3. Display four operations:
#    - Addition
#    - Subtraction
#    - Multiplication
#    - Division
# 4. Ask the user to select an operation.
# 5. Calculate and display the result.
# 6. Handle division by zero.


number1 = 0
number2 = 0
operation = 0
total = 0

while True:
    print("*" * 10)
    print("Calculator ")
    print("*" * 10)

    operation = (int(input("1 Addition - 2 Subtraction - 3 Multiplication 4 - Division : " )))
    if operation == 0:
        break
    number1 = (int(input(" Please enter number 1:")))
    number2 = (int(input(" Please enter as number 2:")))
#    operation = (int(input("1 Addition - 2 Subtraction - 3 Multiplication 4 - Division : " )))

    if operation == 1 :
        total = number1 + number2
    elif operation == 2 :
        total = number1 - number2
    elif operation == 3 :
        total = number1 * number2
    elif operation == 4 :
    
      try:
        total = number1 / number2
      except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
    
    elif operation == 0:
        break

    print('')
    print(f"The Total is: {total}" )
    print('')

    