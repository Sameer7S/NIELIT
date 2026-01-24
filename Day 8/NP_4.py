import numpy as np

# Numpy Broadcasting means the ability of numpy to treat arrays of different shapes during arithmetic operations.
# The smaller array is "broadcast" across the larger array so that they have compatible shapes.
# This broadcasting allows numpy to perform operations on arrays of different sizes without the need for explicit replication of data.

# Example of broadcasting
# a = np.array([[1,2,3,4],    # 2D array of shape 3:4
#               [5,6,7,8],
#               [9,10,11,12]])
# b= np.array([2,4,6,8])      # 1D array of shape 1:4, np broadcasting make it ([2,4,6,8],[2,4,6,8],[2,4,6,8])
# print("Sum of 2D array and 1D array :\n",a+b)

# Iterating elements of array
a = np.array([[1,2,3,4],
              [5,6,7,8],
              [9,10,11,12]])
print(a)
for x in np.nditer(a):
    print(x, end =', ')