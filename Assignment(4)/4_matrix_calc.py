'''
Description: Performs matrix addition, subtraction, and multiplication.
'''

import numpy as np

def show(matrix):
    for i in matrix:
        print(i)


def input_matrix(r, c):
    matrix = []
    for i in range(r):
        row = []
        for j in range(c):
            num = int(input(f"Enter value at ({i},{j}): "))
            row.append(num)
        matrix.append(row)
    return np.array(matrix)


def matrix_calc():
    try:
        #input matrix 1
        r1 = int(input("Enter the rows of matrix 1: "))
        c1 = int(input("Enter the columns of matrix 1: "))

        print("Enter Matrix 1:")
        m1 = input_matrix(r1, c1)

        #input matrix 2
        r2 = int(input("\nEnter the rows of matrix 2: "))
        c2 = int(input("Enter the columns of matrix 2: "))

        print("Enter Matrix 2:")
        m2 = input_matrix(r2, c2)

        #addition and subtraction
        if r1 == r2 and c1 == c2:
            print("\nAddition")
            show(m1 + m2)

            print("\nSubtraction")
            show(m1 - m2)
        else:
            print("\nCan't add/subtract (size mismatch!)")

        #multiplication
        if c1 == r2:
            print("\n Multiplication ")
            show(np.dot(m1, m2))
        else:
            print("\nCan't multiply (invalid size!)")

    except:
        print("Invalid input!")


matrix_calc()