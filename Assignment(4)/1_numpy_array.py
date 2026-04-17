'''
Description: Generates a NumPy array and calculates the total sum, mean, maximum, and minimum values.
'''

import numpy as np

def array_calc():
    #generate array
    data = np.array([10, 20, 30, 40, 50])
    
    #calculate operations 
    total_sum = np.sum(data)
    mean_val = np.mean(data)
    max_val = np.max(data)
    min_val = np.min(data)
    
    #display the result
    print(f"Array: {data}")
    print(f"Total Sum: {total_sum}")
    print(f"Mean Value: {mean_val}")
    print(f"Smallest Value: {min_val}")
    print(f"Largest Value: {max_val}")

array_calc()