#program to create a function that accepts two integers and displays arithmetic operations

def calculate(a, b):
    add = num1 + num2
    sub = num1 - num2
    mul = num1 * num2
    div = num1 / num2

    #output
    print(f"Addition: {num1} + {num2} = {add}")
    print(f"Subtraction: {num1} - {num2} = {sub}")
    print(f"Multiplication: {num1} * {num2} = {mul}")
    print(f"Division: {num1} / {num2} = {div}")

#input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

calculate(num1, num2)

