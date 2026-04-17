#program to take two integer inputs from the user and display the results

#input 
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

#process 
add = num1 + num2
mul = num1 * num2
div = num1 / num2
mod = num1 % num2
expo = num1 ** num2

#output
print(f"Addition: {num1} + {num2} = {add}")
print(f"Multiplication: {num1} * {num2} = {mul}")
print(f"Division: {num1} / {num2} = {div}")
print(f"Modulus: {num1} % {num2} = {mod}")
print(f"Exponentiation: {num1} ** {num2} = {expo}")

