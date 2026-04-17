#program to accept a list of numbers from the user and return a new list with all duplicates removed and the numbers sorted in ascending order

alist = []
num = int(input("Enter the number of numbers you want to add: "))
for i in range(num):
    number = int(input(f"Enter the number {i+1}: "))
    alist.append(number)

print("Your current list is: ",alist)
aset = set(alist) #change to a set to remove duplicates
new_list = list(aset) #back to list
new_list.sort()

print("Your upgraded list is: ",new_list)