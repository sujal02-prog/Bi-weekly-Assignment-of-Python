#program to input the marks of 6 subjects

#input
marks = []
for i in range(6):
    m = float(input(f"Enter marks for subject {i+1}: "))
    if m > 100 or m < 0:
        print("Invalid Input")
        break
    marks.append(m)

#calculating total, average, and percentage
total = sum(marks)
average = total / 6
percentage = (total / 600) * 100

#determining the grade
grade = ""
if percentage >= 85:
    grade = "Distinction"
elif percentage >= 70:
    grade = "First Division"
elif percentage >= 55:
    grade = "Second Division"
elif percentage >= 45:
    grade = "Third Division"
else:
    grade = "Fail"

#display 
print(f"Total Marks: {total}")
print(f"Average Marks: {average}")
print(f"Percentage: {percentage}%")
print(f"Grade: {grade}")