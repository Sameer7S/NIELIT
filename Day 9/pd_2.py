import pandas as pd

# Accessing data from series with position

s = pd.Series([1, 2, 3, 4, 5],index=['a', 'b', 'c', 'd', 'e'])
# print("Series :\n", s)
# print("First element in series :", s['a'])  # Accessing the first element by index label

# DataFrame creation

#1
df = pd.DataFrame()
# print(df)  # Empty DataFrame

#2 
data2 = [1,2,3,4,5]   # List
df2 = pd.DataFrame(data2, columns=['Numbers'])
# print("DataFrame with a single column:\n", df2)  # DataFrame with a single column

#3
data3 = {'Name': ['Sameer', 'Kuanl', 'Aniket', 'Indrajeet'], 'Age': [21, 22, 23, 24]} # Dictionary of Lists
df3 = pd.DataFrame(data3, index=[1, 2, 3, 4])
# print("DataFrame from dictionary of lists:\n", df3) # DataFrame of multiple columns

#4
data4 = [{'a': 1, 'b': 2},{'a': 5,'b':10,'c':20}]  # List of dictionaries - empty values will be filled with NaN
df4 = pd.DataFrame(data4)
# print("Dataframe from list of dictionaries :\n",df4)

#5
data5 = {'one':pd.Series([1,2,3],index=['a','b','c']), 'two':pd.Series([1,2,3,4],index=['a','b','c','d'])}
df5 = pd.DataFrame(data5)
# print("Dataframe from dictionary of series :\n",df5)  # DataFrame from dictionary of Series
# print("Column 1 :\n",df5['one'])  # Accessing column 'one'


#6 DataFrame from dictionary of Series 

data6 = {'Student': pd.Series(['Sameer', 'Kuanl', 'Aniket', 'Indrajeet', 'Rahul'], index = [1, 2, 3, 4, 5]),
        'Maths':pd.Series([90, 80, 70, 75, 85],index = [1, 2, 3, 4, 5]),
        'Science':pd.Series([88, 89, 78, 71, 78],index = [1, 2, 3, 4, 5]),
        'English':pd.Series([95, 85, 75, 80, 90], index = [1, 2, 3, 4, 5]),
        'Hindi':pd.Series([80, 70, 75, 85, 87], index = [1, 2, 3, 4, 5])}
df6 = pd.DataFrame(data6)
# print("DataFrame from dictionary of series :\n",df6)  # DataFrame with multiple subjects and students

#7 DataFrame from dictionary of lists

student_scores = {'Student': ['Sameer', 'Kuanl', 'Aniket', 'Indrajeet', 'Rahul'],
                  'Maths': [90, 80, 70, 75, 85],
                  'Science': [88, 89, 78, 71, 78],
                  'English': [95, 85, 75, 80, 90],
                  'Hindi': [80, 70, 75, 85, 87]}
df7 = pd.DataFrame(student_scores)
df7.index = [1, 2, 3, 4, 5]  # Custom index
df7.index.name = "Serial No" # Naming the index as 'Serial No'
## df7.set_index('Student', inplace=True) # Setting 'Student' column as index // Uncomment to set 'Student' as index
# print("DataFrame from dictionary of lists :\n",df7)  # DataFrame from dictionary of lists