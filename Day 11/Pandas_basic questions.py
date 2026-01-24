import pandas as pd

# 1. Create a Pandas Series from a Python list: [10, 20, 30, 40, 50]. Print the series.
list = [10, 20, 30, 40, 50]
s = pd.Series(list)
# print("Series s :\n", s)

# 2. Create a Series with custom indexes: values [100, 200, 300], index ['a', 'b', 'c'].
s2 = pd.Series([100, 200, 300], index=['a', 'b', 'c'])
# print("Series s2 :\n", s2)

# 3. Print the first 2 and last 2 elements of a Series s.
# print("First 2 elements :\n", s.head(2)) # first question ka series
# print("Last 2 elements :\n", s.tail(2))

# 4. Given a Series s = pd.Series([5, 10, 15, 20, 25]), find the max, min, and sum.
s3 = pd.Series([5, 10, 15, 20, 25])
# print("Max value in s3 :", s3.max())
# print("Min value in s3 :", s3.min())
# print("Sum of all values in s3 :", s3.sum())

# 5. Convert a dictionary {'Math': 90, 'Science': 85, 'English': 88} into a Series.
dict5 = {'Math': 90, 'Science': 85, 'English': 88}
s5 = pd.Series(dict5)
# print("Series from dictiionary :\n",s5)

# 6. Create a DataFrame with: name ['Amit', 'Riya', 'Kiran'], age [20, 19, 21], marks [85, 92, 76].
df6 = pd.DataFrame({'name': ['Amit', 'Riya', 'Kiran'],
                   'age' : [20, 19, 21],
                   'marks' : [85, 92, 76]})
# print("DataFrame df6 :\n", df6)

# 7. From the above DataFrame, select only the name and marks columns.
df7 = df6[['name', 'marks']]
# print("From the above DataFrame df6 select only name and marks column :\n",df7)

# 8. Add a column 'grade' with values ['A', 'A+', 'B'].
df8 = df6.copy()
df8['grade'] = ['A', 'A+', 'B']
# Alternative way to add a new column
#1
# df8 = df6.assign(grade=['A', 'A+', 'B']) # alternative way to add a new column
#2
# grade_values = {'grade' :['A', 'A+', 'B']}
# df8 = pd.concat([df6, pd.DataFrame(grade_values)], axis=1)

# print("DataFrame df8 after adding grade column :\n", df8)

# 9. Filter rows where marks > 80.
df9 = df6[df6['marks'] > 80]
# print("Filtered rows where marks > 80 :\n", df9)

# 10. Sort the DataFrame by age in descending order.
df10 = df6.sort_values(by='age', ascending=False)
# print("DataFrame df10 sorted by age in descending order :\n", df10)

# 11. Load a CSV file named 'students.csv' and print the first 5 rows.
dataset11 = pd.read_csv('Day 11\\Students.csv')
# print("First 5 rows of dataset11 :\n", dataset11.head())

# 12. After loading 'students.csv', check the column names using df.columns.
dataset12 = pd.read_csv('Day 11\\Students.csv')
# print("Column names of dataset12 :\n", dataset12.columns)

# 13. Load a CSV and check how many rows & columns it has.
dataset13 = pd.read_csv('Day 11\\Students.csv')
# print("Shape of dataset13 (rows, columns) :\n", dataset13.shape)
      
# 14. Load a CSV and rename column marks → score.
dataset14 = pd.read_csv('Day 11\\Students.csv')
dataset14 = dataset14.rename(columns={' Marks': 'Score'})
print("Dataset14 after renaming column Marks to Score :\n", dataset14)

# 15. Load a CSV and drop a column called 'age'.
dataset115 = pd.read_csv('Day 11\\Students.csv')
dataset15 = dataset115.drop(columns=[' Age'])
# print("Dataset15 after dropping column Age :\n", dataset15)