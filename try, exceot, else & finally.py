try:
    num1, num2 = eval(input(" \n Enter two numbers:, separated by a comma: "))
    result = num1 / num2
    print("\n The result is", result)

except ZeroDivisionError:
    print("\n Error: Division by zero is error. !!!!")

except SyntaxError:
    print("\n Error: Invalid input. Th comma is missing. Enter numbers separated by a comma like this: 1,2. !!!!")

except:
    print("\n Wrong Input")

else:
    print("\n No Exceptions occurred.")

finally:
    print("Execution completed. This will execute no matter what. \n")

    print("\n Thank you for using the program.")