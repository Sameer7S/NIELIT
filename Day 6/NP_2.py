import numpy as np

# Acessing eliments fron different rows and columns
a = np.array([[1,2],[3,4],[5,6]])
# print(a[0,1])
# print(a[2,0])

A1 = np.array([1,2,3,10,15,4])
# print("The munimmun element :",A1.min())
# print("The maximun element :",A1.max())
# print("Sum of elements :",A1.sum())

a1 = np.array([[1,2,30],
               [10,15,4]])
# print("Array a1 :\n",a1)
# print("The maximum element of columns:",a1.max(axis=0))
# print("The maximum element of rows:",a1.max(axis=1))
# print("Square root of elements :\n",np.sqrt(a1))
# print("Standard deviation of elements :",np.std(a1))

# np.vstack() np.hstack() - arrays ko vertically or horizontally ek saath jion kar ke likh deta hai
a2 = np.array([[2,3,4],
               [5,6,7]])

a4 = np.array([[2,4,6],
               [7,8,9]])
# print("Array vertically concatenated\n",np.vstack((a2,a4)))
# print("Array horizontally concatenated\n",np.hstack((a2,a4)))


# Practice Questions : Numpy, Arrays

#1. Create two array of size (3, 3) and print their sum and multiplication.
def ans1():
    a1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
    a2 = np.array([[10,11,12],[13,14,15],[16,17,18]])
    print("Sum of arrays :\n",a1+a2)
    print("Product of arrays :\n",a1*a2)
# ans1()

#2. Create an array of size 10 and calculate square root and standard deviation.
def ans2():
    array = np.array([1,2,3,4,5,6,7,8,9,10])
    print("Square root of items :\n",np.sqrt(array))
    print("Standard deviation of array :\n",np.std(array))
# ans2()

#3. Print size and dimension of above arrays.
def ans3():
    array = np.array([1,2,3,4,5,6,7,8,9,10])
    print("Size of array :", array.size)
    print("Dimension of array :",array.ndim)
# ans3()

#4. Create a numpy array with following columns: hindi, English, science, math and commerce with data type int32.
# a. Insert at least 10 rows in the above array.
# b. Display size and shape of the array.
# c. Print sum of each column.
# d. Print maximum element from each column.
# e. Print sum of 1,4,5 row.
dtype = [                      # Using a NumPy Structured Array (supports column names)
    ('Hindi', 'int32'), # NumPy structured arrays store column names internally but they do NOT display them in a table format.
    ('Science', 'int32'), # Only Pandas DataFrame displays tables nicely.
    ('English', 'int32'),
    ('Math', 'int32'),
    ('Commerce', 'int32')]
#a
array4 = np.array([
    (78, 85, 92, 88, 90),
    (67, 72, 80, 75, 70),
    (90, 88, 95, 92, 94),
    (55, 60, 58, 62, 59),
    (82, 79, 84, 80, 83),
    (70, 68, 72, 74, 69),
    (95, 91, 94, 96, 93),
    (60, 65, 63, 67, 61),
    (88, 82, 89, 85, 87),
    (76, 80, 78, 79, 77)
    ], dtype=dtype)
# print(array4.dtype) # [('Hindi', '<i4'), ('Science', '<i4'), ('English', '<i4'), ('Math', '<i4'), ('Commerce', '<i4')] --> to ye int32 kya hai 👉 int32 means 32-bit integer (can store numbers from −2,147,483,648 to 2,147,483,647) size 4 bytes
# print(array4)
# print(array4['Hindi'])   # Prints data from Hindi column

##b
# print("Size of the array :",array4.size)
# print("Shape of the array :",array4.shape)

##c
# print("Sum of each column :")
# for col in array4.dtype.names:
#     print(col, "->", np.sum(array4[col]))

##d
# print("Maximun element from each column :")
# for col in array4.dtype.names:
#     print(col, "->", np.max(array4[col]))

##e
# sum_rows = np.sum(np.array([list(array4[0]), list(array4[3]), list(array4[4])]),axis=0)
# row_145 = np.array([list(array4[0]), list(array4[3]), list(array4[4])])
# sum_rows = np.sum(row_145,axis=0)
# print("Sum of 1,4,5 row:", sum_rows)

#5. Create an array of size (3, 4) and reshape to (4, 3).
def ans5():
    array = np.array([[1,2,3,4],
                      [5,6,7,8],
                      [9,10,11,12]])
    reshaped_arr = array.reshape(4,3)
    print("Reshaped array of shape (4,3) :\n",reshaped_arr)
# ans5()

#6. Create an empty array of size (3, 3).
def ans6():
    array = np.empty((3,3))
    print("An empty array of size (3, 3) :\n",array)
    print(array.dtype)  # By default dtype float64 hai
# ans6()

#7. Create an array using a list.
def ans7():
    list = [1,2,3,4],[5,6,7,8]
    array = np.array(list)
    print("An array using list :\n",array)
# ans7()

#8. Create a new array using tuple.
def ans8():
    tuple = (1,2,3,4),(5,6,7,8)
    array = np.array(tuple)
    print("An array using tuple :\n",array)
# ans8()

#9. Create an array for a given range of elements between 2 to 40 step by 3.
def ans9():
    array  =np.arange(2,40,3)
    print("An array for a given range of elements between 2 to 40 step by 3 :\n",array)
# ans9()

#10. Create an evenly spaced array of 10 values between 5 to 35.
def ans10():
#    array = np.arange(6,34,3)
    array = np.linspace(5,35,10) # linspace(start, stop, num) - num is number of values to be generated between start and stop
    print("An evenly spaced array of 10 values between 5 to 35 :\n",array)
# ans10()

#11. Round the array of 10 elements by 2 decimal places.
def ans11():
    array = np.array([3.4567, 7.8912, 1.2345, 9.8765, 4.4444,2.7182, 6.6666, 8.9999, 5.5555, 0.1234])
    rounded_array = np.round(array, 2)
    print("Rounded array:", rounded_array)
# ans11()

#12. Write a python program to print the floor values of above array.
def ans12():
    array = np.array([3.4567, 7.8912, 1.2345, 9.8765, 4.4444,2.7182, 6.6666, 8.9999, 5.5555, 0.1234])
    floor_values = np.floor(array)
    print("Floar value of array :\n",floor_values)
# ans12()

#13. Write a python program to print the ceiling values of above array.
def ans13():
    array = np.array([3.4567, 7.8912, 1.2345, 9.8765, 4.4444,2.7182, 6.6666, 8.9999, 5.5555, 0.1234])
    ceiling_values = np.ceil(array)
    print("Ceiling value of array ;\n",ceiling_values)
# ans13()
# A ceiling value (also called ceil) of a number is:
# 👉 The smallest integer that is greater than or equal to the number.
# In simple words:
# Round UP to the nearest integer
# Even if the decimal part is tiny, it still rounds up

# ✅ Examples
# Number	Ceiling Value
# 3.1	        4
# 3.0	        3
# 3.999	    4
# -2.3	   -2
# -2.9	   -2

# If the number is positive, ceiling always goes UP.
# If the number is negative, ceiling goes toward 0 (still the smallest integer ≥ number).

#14. Create an array of (4,4).
#a. Find the maximum element for each row and column.
#b. Find the minimum elements for each row and column.
#c. Print the row wise and column range of above array.
def ans14():
    array = np.arange(16)
    array1 = array.reshape((4,4))
    print("An array of (4,4) :\n",array1)
    #a
    print("Maximum element of each row :",array1.max(axis=1))
    print("Maximum element of each column :",array1.max(axis=0))
    #b
    print("Minimum element of each row :",array1.min(axis=1))
    print("Minimum element of each column :",array1.min(axis=0))
    #c
    row_ranges = array1.max(axis=1) - array1.min(axis=1)
    print("Row-wise ranges (max - min for each row) :", row_ranges)

    col_ranges = array1.max(axis=0) - array1.min(axis=0)
    print("Column-wise ranges (max - min for each column) :", col_ranges)
# ans14()

#15. Print 10th, 30th, 60th, 75th and 90th percentile for each columns of above array.
def ans15():
    array = np.arange(16)
    array1 = array.reshape((4,4))
    print("An array of (4,4) :\n",array1)

    percentiles = [10, 30, 60, 75, 90]

    print("\nPercentiles for each column:")   # nhi samajh aaya ✅
    for p in percentiles:
        result = np.percentile(array1, p, axis=0)
        print(f"{p}th percentile:", result)
# ans15()

#16. Print median and mean of a (5,3) array. Also print the mean of each row and column.
def ans16():
    array1 = np.array([[1,2,3],
                       [4,5,6],
                       [7,8,9],
                       [10,11,12],
                       [13,14,15]])
    print("Array of shape (5,3) :\n",array1)
    print("Median of array1 :",np.median(array1))
    print("Mean of array1 :",np.mean(array1))

    # row = [1,2,3,4,5]
    # for i in row:
    #     mean = np.mean(array1,axis=1)
    #     print(f"Mean of row {i} :",mean)
    # mean of each row 
    row_means = np.mean(array1, axis=1)

    for i, mean in enumerate(row_means, start=1):   ##*
        print(f"Mean of row {i} :", mean)
    # mean of each column
    column_means = np.mean(array1, axis=0)

    for i, mean in enumerate(column_means, start=1):
        print(f"Mean of column {i} :", mean)
# ans16()

#17. Sort the above array column wise.
def ans17():
    array1 = np.array([[1,2,3],
                       [4,5,6],
                       [7,8,9],
                       [10,11,12],
                       [13,14,15]])
    sorted_array = np.sort(array1, axis=0)
    descending_array = sorted_array[::-1]
    print("Shorted array in column wise descending order :\n",descending_array)
# ans17()
#18. Create an array with column header as id, name, salary. Use dtype= object for name.
def ans18():
    dtype = [('id','object'),
             ('name','object'),
             ('salary','int')]
    array18 = np.array([], dtype=dtype)
     
    # a. Enter 5 records randomly.
    array18 = np.array([(1,'Sameer',50000),
                         (2,'Summer',80000),
                         (3,'Kunal',100000),
                         (4,'Aniket',75000),
                         (5,'Indrajeet',95000)],dtype=dtype)
    print("Array 18 :\n",array18,"\n")
    
    # b. Sort the array.
    sorted_default = np.sort(array18, order='id')
    print("Sorted by ID (default) :\n",sorted_default,"\n")

    # c. Sort the array on the basis of name.
    sorted_name = np.sort(array18, order='name')
    print("Sorted by Name :\n",sorted_name,"\n")

    # d. Sort the array on the basis of salary.
    sorted_salary = np.sort(array18, order='salary')
    print("Sorted by Salary :\n",sorted_salary,"\n")
    
    # e. Print the index of sorted array.
    print("Index order when sorted by ID :",np.argsort(array18,order='id'))
    # print("Index order when sorted by ID :",np.argsort(sorted_default))
# ans18()