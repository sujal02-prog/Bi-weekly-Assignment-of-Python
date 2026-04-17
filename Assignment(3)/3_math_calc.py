'''
Description: Performs math operations on user-provided integers and shows results to a file with time.
'''

import datetime

def calc(nums): #function for different calculation
    add = sum(nums)

    sub = nums[0]
    for n in nums[1:]:
        sub -= n

    mul = 1
    for n in nums:
        mul *= n

    div = nums[0]
    for i in nums[1:]:
        if i == 0:
            return "Error: Division by zero"
        div /= i

    return add, sub, mul, div


def save(nums, result):
    time = datetime.datetime.now() #shows current date

    with open("results.txt", "a") as f: #saves the data in the file
        f.write("Time: " + str(time) +"\n")
        f.write("Numbers: " + str(nums) +"\n")
        f.write("Addition: " + str(result[0]) +"\n")
        f.write("Subtraction: " + str(result[1]) +"\n")
        f.write("Multiplication: " + str(result[2]) +"\n")
        f.write("Division: " + str(result[3]) +"\n")


def show_data():
    print("\nDisplaying File Data:") 
    try:
        with open("results.txt", "r") as f: #shows the data from the file
            print(f.read())
    except FileNotFoundError:
        print("No file found!")


def calculation():
    while True:
        print("\n1. Perform Calculation")
        print("2. Exit")

        choice = input("Enter the choice: ")

        if choice == "1":
            nums = []
            n = int(input("Enter the number of elements: "))

            for i in range(n):
                num = int(input(f"Enter number {i+1}: "))
                nums.append(num)
            result = calc(nums)
            save(nums, result)
            print("Calculation Saved!")

        elif choice == "2":
            show_data()
            print("Good Bye, Have a great day!")
            break

        else:
            print("Invalid choice")


calculation()