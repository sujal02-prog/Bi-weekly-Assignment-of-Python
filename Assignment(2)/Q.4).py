#a function that takes a list of numbers as input and returns a dictionary and shows how many times each number occurs

def list_to_dict(alist,s):
    count = 0
    for i in alist:
        for j in alist:
            if s == j:
                count = count+1
        return count
        
alist = []
aset = set({}) #no repetitve when calculating
adict = {}

#limit to list
x = int(input("Enter the number of items you want to add:")) 
for i in range(x):
    y = int(input(f"Enter the number {i+1}: "))
    alist.append(y)
    aset.add(y)

for i in aset:
    z = list_to_dict(alist,i)
    adict[i]=z

print(adict)

