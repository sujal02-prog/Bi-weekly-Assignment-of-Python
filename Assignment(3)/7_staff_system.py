'''
Description: Manages staff records, saves data to 'staff.csv', and allows viewing.
'''

import csv #to read and write csv file

#staff class created
class Staff: 
    def __init__(self, emp_id, name, address, phone, status, dependents, salary):
        self.emp_id = emp_id
        self.name = name
        self.address = address
        self.phone = phone
        self.status = status
        self.dependents = dependents
        self.salary = salary

    def view_list(self):  #to show the data of staff
        return [self.emp_id, self.name, self.address, self.phone, self.status, self.dependents, self.salary]


def add_staff(): #to add staff
    try:
        emp_id = input("Enter employee ID: ")
        name = input("Enter full name: ")
        address = input("Enter address: ")
        phone = input("Enter phone number: ")
        status = input("Enter marital status: ")
        dependents = input("Enter number of dependents: ")
        salary = input("Enter salary: ")

        s = Staff(emp_id, name, address, phone, status, dependents, salary) #s object created

        with open("staff.csv", "a", newline="") as f:  #write data to file
            writer = csv.writer(f)
            writer.writerow(s.view_list())

        print("Staff added successfully!")

    except Exception:
        print("Error while adding staff!")


def show_staff():
    try:
        print("\nStaff Data:")
        with open("staff.csv", "r") as f:  #display data from file
            reader = csv.reader(f)
            for i in reader:
                print("ID:", i[0])
                print("Name:", i[1])
                print("Address:", i[2])
                print("Phone:", i[3])
                print("Status:", i[4])
                print("Dependents:", i[5])
                print("Salary:", i[6])

    except FileNotFoundError:
        print("No staff records found!")


def staff_system():
    while True:
        print("\n1. Add Staff")
        print("2. Show Staff")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_staff()

        elif choice == "2":
            show_staff()

        elif choice == "3":
            print("Good Bye, Have a great time!")
            break

        else:
            print("Invalid choice!")


staff_system()