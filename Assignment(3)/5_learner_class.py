'''
Description: Defines a Learner class and displays details of an instantiated object.
'''

#learner class created
class Learner:
    def __init__(self, roll_no, full_name, address, year, program, group):
        self.roll_no = roll_no
        self.full_name = full_name
        self.address = address
        self.year = year
        self.program = program
        self.group = group

    def show(self):
        print("\nLearner Details:")
        print("Roll No:", self.roll_no)
        print("Name:", self.full_name)
        print("Address:", self.address)
        print("Year:", self.year)
        print("Program:", self.program)
        print("Group:", self.group)


#taking input
roll = input("Enter roll no: ")
name = input("Enter full name: ")
address = input("Enter address: ")
year = input("Enter enrollment year: ")
program = input("Enter program: ")
group = input("Enter group: ")

#object l1 created
l1 = Learner(roll, name, address, year, program, group)

#displaying details
l1.show()