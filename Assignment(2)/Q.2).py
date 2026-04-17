#program to implement separate functions for the following mathematical operations

def add(a,b):
    return a + b
def mul(a,b):
    return a * b 
def div(a,b):
    if b == 0:
        return "Can't divide by Zero"
    return a / b 
def floor_div(a,b):
    if b == 0:
        return "Can't divide by Zero"
    return a // b 
def expo(a,b):
    return a ** b 

#input 
num = int(input("Enter a number :"))
num1 = int(input("Enter another number :"))

#print 
print(f"Sum is: {add(num,num1)}")
print(f"Product is: {mul(num,num1)}")
print(f"Division is: {div(num,num1)}")
print(f"Floor Division is: {floor_div(num,num1)}")
print(f"Exponentiation is: {expo(num,num1)}")






