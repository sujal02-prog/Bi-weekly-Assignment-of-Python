#program to find numbers divisible by 9 but not by 6

#input range  
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

#calculation 
num = []
for i in range(start, end + 1):
    if i % 9 == 0 and i % 6 != 0:
        num.append(i)

#display 
print(f"Numbers between {start} and {end} divisible by 9 but not by 6: {num}")

