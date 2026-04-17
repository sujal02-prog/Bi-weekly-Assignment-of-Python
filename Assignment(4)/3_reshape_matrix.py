'''
Description: Creates random array, sorts it, and reshapes it.
'''

import numpy as np

#creates array (12 elements)
random_arr = np.random.randint(1, 100, 12)

print("Original array: ",random_arr)
 
#sort array
random_arr.sort()

print("\nSorted array: ", random_arr)

#reshape (3 x 4)
arr_matrix = random_arr.reshape(3, 4)

print("\nReshaped matrix (3x4):")
print(arr_matrix)

