#program to determine whether entered number is positive even, positive odd, negative even, or negative odd.

#input 
num = int(input("Enter an integer: "))

#calculation and logic 
if num > 0:
    if num % 2 == 0:
        print("The number is positive even.")
    else:
        print("The number is positive odd.")
elif num < 0:
    if num % 2 == 0:
        print("The number is negative even.")
    else:
        print("The number is negative odd.")
else:
    print("The number is zero.")

