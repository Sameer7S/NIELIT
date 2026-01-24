import numpy as np

# Creating a empty array using Numpy.empty().

# arr = np.empty((3,2),dtype=int)
# print(arr)

# numpy.zeros() initialises each element of array with 0.

# array = np.zeros((3,2),dtype = int)
# print(array)

# numpy.ones() initialises each element of array with 1.

# array1 = np.ones((3,2),dtype = int)
# print(array1)

# numpy.asarray() converts different data type like list, tuple into array.

# list = (1,2,3,4,5,6,7)
# a = np.asarray(list)
# print(type(a))
# print(a)

# tuple = (1, 2, 3, 4, 5)
# a = np.asarray(tuple)
# print("Array from tuple:\n", a)
# print("Type of a:", type(a))


# np.arrange - gives values from a range (also with defined steps.)

# arr = np.arange(10,20,2)
# print("Array with values from 10 to 20 with steps 2 :\n",arr)

#numpy linspace - gives number of values in a defined range.

# arr1 = np.linspace(1,10,5) # linspace(start, stop, num) - num is number of values to be generated between start and stop
# print("Array with 5 values between 1 and 10 :\n",arr1)

# NOTE [Kunal] ---------------------------------------------------------------------------------------------------------------------------
# C style means row-major order hota hai, jisme pehle rows ko store kiya jata hai. For example, agar humare paas ek 2D array hai:
# [[1, 2, 3], 
#  [4, 5, 6]]
# toh C style me ye memory me is tarah store hoga: 1, 2, 3, 4, 5, 6.

# ( F ) Fortran style means column-major order hota hai, jisme pehle columns ko store kiya jata hai. Usi 2D array ke case me:
# [[1, 2, 3],
#  [4, 5, 6]]
# Fortran style me ye memory me is tarah store hoga: 1, 4, 2, 5, 3, 6.
                                
# ---------------------------------------------------------------------------------------------------------------------------------