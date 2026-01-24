import pandas as pd

# CSV -- Comma Separated Values

dataset = pd.read_csv('Day 11/Dataset.csv')
print("Dataset :\n", dataset)
print("\nDataset head :\n", dataset.head()) # print first 5 rows of dataset
print("\nDataset tail :\n", dataset.tail()) # print last 5 rows of dataset
print("\nDataset info :\n", dataset.info())   # prints information about the dataset
print("\nDataset describe :\n", dataset.describe()) # print statistical summary of numerical columns

print("\nColumns in the dataset :\n", dataset.columns) # prints the column names of the dataset
print("\nShape of the dataset :\n", dataset.shape) # print shape of the dataset (rows, columns)
print("\nData types of each column :\n", dataset.dtypes) # print data types of each column
print("\nIndex info of the dataset :", dataset.index) # print index info of the dataset

print("\nUnique values in price series :\n", dataset['price'].unique()) # print unique values in a specific column
print("\nNumber of occurrences of each unique value in price series :\n", dataset['price'].value_counts()) # No of occurrences of each unique value in a specific column
print("\nMean value of a specific column (price) :\n", dataset['price'].mean()) # print mean value of a specific column
print("\nMedian value of a specific column :\n", dataset['price'].median()) # print median value of a specific column
