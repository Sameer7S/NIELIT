import pandas as pd

#1 DataFrame Column Accessing, Adding and Deleting
d = {'one': pd.Series([1, 2, 3], index=['a', 'b', 'c']),
     'two': pd.Series([1,2,3,4], index=['a', 'b', 'c','d'])}

df = pd.DataFrame(d)
# print("DataFrame from dictionary of series :\n",df)
# print("Column 1 :\n",df['one'])
# print("Column 2 :\n",df['two'])

df['three'] = pd.Series([10, 20, 30], index=['a', 'b', 'c']) # adding a new column 'three'
# print("DataFrame after adding column 'three':\n",df)

df['four'] = df['one'] + df['three'] # adding a new column 'four' by adding columns 'one' and 'three'
# print("DataFrame after adding column 'four':\n",df)

del df['four']  # deleting the column 'four' using del keyword
# print("After deleting the column 'four':\n",df)

df.pop('three')  # pops out the column 'three' - deleting column three using pop() method 
# print("After popping the column 'three':\n",df)

#2 DataFrame Row Accessing using loc and iloc
df2 = pd.DataFrame({'Age': [20, 21, 22, 23, 24,25,26],
                   'Color': ['Blue', 'Green', 'Red', 'White', 'Gray','Black','Red'],
                   'Food': ['Pizza', 'Burger', 'Paneer', 'Biryani', 'Pasta','Rice','Noodles'],
                   'Height': [5.5, 6.0, 5.8, 5.9, 5.7,6.1,5.4],
                   'Score': [85, 90, 78, 88, 90,80,80],
                   'State': ['NY', 'CA', 'TX', 'FL', 'IL','WA','NV']
                   }, index=['a', 'b', 'c', 'd', 'e','f','g'])
# print("Original DataFrame:\n", df2)
# print("\nData for row 'a':\n",df2.loc['a']) # Accessing row with label 'a'
# print("\nData for row at index position 2:\n",df2.iloc[2]) # Accessing row at index position 2