"""
Description: This program reads student information from 'records.csv' and displays the content in a readable format.
"""

import csv

def readfromcsv():
    try:
        with open("records.csv", "r") as file: #open file and reads from it
            reader = csv.DictReader(file)

            for row in reader:
                print("\nName:", row["student_name"]) #shows file value
                print("Roll:", row["roll_no"])
                print("Program:", row["program"])
                print("Year:", row["year"])
                print("Group:", row["group"])

    except FileNotFoundError: #if file not found
        print("File not found! Please create 'records.csv' first.")

readfromcsv()
