'''
Description: Takes a list of numbers, sorts it, and shows slices.
'''

# take input
nums = []
num = int(input("Enter the number of elements you want(must be more than 12): "))
for i in range(num):
    number = int(input(f"Enter number {i+1}: "))
    nums.append(number)

#sort list
nums.sort()
print("Sorted list:", nums)

#slicing operations
print("Index 3 to 6:", nums[3:7])
print("Index 6 to 9:", nums[6:10])
print("Index 4 to 10:", nums[4:11])