#program to display all prime numbers within a user-defined range

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

#input 
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

#finding prime number
prime = []
for i in range(start, end+1, 1):
    if is_prime(i):
        prime.append(i)

#display 
print(f"Prime numbers in the range {start} to {end}: {prime}")
print(f"Count of prime numbers: {len(prime)}")
print(f"Sum of prime numbers: {sum(prime)}")

