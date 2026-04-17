#program to create a function that accepts one string as input and checks whether it is Armstrong or not

def is_armstrong(nums):
    num = int(nums)
    length = len(nums)
    total = 0
    temp = num
    
    while temp > 0:
        digit = temp % 10
        total += digit ** length
        temp //= 10
    
    if total == num:
        print(f"{num} is an Armstrong number")
    else:
        print(f"{num} is not an Armstrong number")

#input from user
num = input("Enter a number: ")
is_armstrong(num)