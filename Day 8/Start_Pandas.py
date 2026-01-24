import numpy as np
import pandas as pd 

# There are 2 types of data structures in pandas : 1.Series 2.DataFrame

## Series
s = pd.Series()
# print(s)

data = np.array(['a','b','c','d'])    # 1D Array using numpy
s = pd.Series(data)
# print("Data in Series :\n",s)
## DataFrame
df = pd.DataFrame(data,columns =["char"])
df.index.name = "index"
# print("Data in DataFrame :\n",df)

data = {'a':0,'b':1,'c':2}    # Dictionary
s7 = pd.Series(data)      # Series me data vertically column me store hota hai or DataFrame me horizontally vertically dono row and column me store hota hai
# print("Data in Series :\n",s7)

# s = pd.Series(5,index=[0,1,2,3])
# print("Data in Series :\n",s)

# Creating Series and DataFrame using different data inputs
# 1. From a list
data = [10,20,30,40,50]
s1 = pd.Series(data,index=['A','B','C','D','E'])
df1= pd.DataFrame(data, columns=['Numbers'], index=['A','B','C','D','E'])
# print("Data in Series 1:\n", s1)
# print("Data in DataFrame 1:\n", df1)

# 2. From a dictionary
data = {'a':10, 'b':20, 'c':30, 'd':40}
s2 = pd.Series(data)
df2= pd.DataFrame(data, index=['Values'])
# print("Data in Series 2:\n", s2)
# print("Data in DataFrame 2:\n", df2)

# 3. From a NumPy array
data = np.array([[2,4,6],[8,10,12],[14,16,18]])
s3 = pd.Series(data.flatten(), index=['A','B','C','D','E','F','G','H','I'])
df3= pd.DataFrame(data, columns=['Col1','Col2','Col3'], index=['Row1','Row2','Row3']) # 3x3 DataFrame
# print("Data in Series 3:\n", s3)
# print("Data in DataFrame 3:\n", df3)

# 4. From a scalar value
data = 7
s4 = pd.Series(data, index=['A','B','C','D'])
df4= pd.DataFrame(data, index=['Row1','Row2','Row3',], columns=['Value'])
# print("Data in Series 4:\n", s4)
# print("Data in DataFrame 4:\n", df4)

# difference between Pandas Series and Pandas DataFrame 👇

# | Basis        | **Series**                                          | **DataFrame**                                                   |
# | ------------ | --------------------------------------------------- | --------------------------------------------------------------- |
# | Definition   | A **Series** is a **one-dimensional** labeled array | A **DataFrame** is a **two-dimensional** labeled data structure |
# | Structure    | Like a **single column** in Excel                   | Like an **Excel sheet / table**                                 |
# | Data         | Can store only **one column** of data               | Can store **multiple columns** of different data types          |
# | Axes         | Has **one axis** (index)                            | Has **two axes** (rows and columns)                             |
# | Example      | Marks of one subject                                | Marks of all subjects of students                               |
# | Creation     | `pd.Series([10,20,30])`                             | `pd.DataFrame({'A':[10,20],'B':[30,40]})`                       |
# | Use          | Used for **single variable data**                   | Used for **tabular data**                                       |
# | Column Names | Has only **index**, no column name                  | Has both **row index and column names**                         |

# Example
s = pd.Series([85, 99, 78, 88])
# print("Data in Series:\n", s)

df = pd.DataFrame({
    'Math': [85, 99, 78],
    'Science': [88, 94, 80]
})
# print("\nData in DataFrame:\n", df)