# Numpy - Numeric Python, Travis Oliphant created in 2005, Use - Data Analysis, Scientific Computing

import numpy as np

# Converting list into 1D array using np.array([value1,value2,...])
a = np.array([1,2,3,4,5])
# print("1D Array :\n", a)
# print(type(a))

# 2D array
a2 = np.array([[1,2,3,4,5],[6,7,8,9,10]])
# print("2D Array :\n",a2)

# 3D array
a3 = np.array([[[1,2,3],[4,5,6],[7,8,9]],[[10,11,12],[13,14,15],[16,17,18]]])
# print("3D Array :\n",a3)
# print("Shape of the array a3 :",a3.shape)  # (2, 3, 3) - 2 depth, 3,3 rows and columns

# Converting 1D array into 3 rows 4 columns
a1 = np.array([1,2,3,4,5,6,7,8,9,10,11,12]).reshape(3,4)  # 1D array ko reshape kiye (3:4) shape me to 2D array bana
# print("Array a1 :\n",a1)
# print("Array item size :",a1.itemsize) # size of each element in bytes
# print(a1.dtype)                        # data type of array elements
# print("Shape of array :",a1.shape)
# print("Size of array :",a1.size)
# print(a1.ndim)

a2 = a1.reshape(4,3)
# print("Reshaped array :\n",a2) 