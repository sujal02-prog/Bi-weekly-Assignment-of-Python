#menu-driven program that repeatedly asks the user for numbers and computes the separate sums of positive and negative numbers

#initialize sums
positive_sum = 0
negative_sum = 0

while True:
    #display menu
    print("Menu:")
    print("1. Enter a number")
    print("2. Exit")

    #takes user choice
    choice = input("Enter your choice: ")

    if choice == '1':
        num = float(input("Enter a number: "))
        if num > 0:
            positive_sum += num
        elif num < 0:
            negative_sum += num
    elif choice == '2':
        break
    else:
        print("Invalid choice! Please try again.")

#display the results
print(f"Sum of positive numbers: {positive_sum}")
print(f"Sum of negative numbers: {negative_sum}")

