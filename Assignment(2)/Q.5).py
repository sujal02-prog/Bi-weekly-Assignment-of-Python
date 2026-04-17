#unction that accepts a list of student names and returns the names sorted in reverse alphabetical order

students =[]
num = int(input("Enter the number of students: "))
for i in range(num):
    student = input(f"Enter the name of student {i+1}: ")
    students.append(student)

students.sort(key=str.lower, reverse = True) #reverse alphabetical order
print(students)
