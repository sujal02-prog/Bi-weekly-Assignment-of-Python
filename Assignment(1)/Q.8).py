#program to compute the factorial of a number entered by the user

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

#input
try:
    num = int(input("Enter a positive integer: "))
    if num < 0:
        raise ValueError
    print(f"Factorial of {num} is: {factorial(num)}")
except ValueError:
    print("Invalid input! Please enter a positive integer.")

