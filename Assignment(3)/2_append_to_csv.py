'''
Description: Takes user input for student details and appends them to 'records.csv'.
'''

import csv

def addtocsv():
    student_name = input("Enter student name: ") #input the data
    roll_no = input("Enter roll number: ")
    program = input("Enter program: ")
    year = input("Enter year: ")
    group = input("Enter group: ")

    with open("records.csv", "a", newline="") as file: #open the file and write the data
        writer = csv.writer(file)
        writer.writerow([student_name, roll_no, program, year, group])

    print("Student added successfully!")

addtocsv()