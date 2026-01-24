import matplotlib.pyplot as plt
import numpy as np

## Vertical Bar Graph

# objects = ["Python", "C++", "Java", "Perl", "Scala", "Lisp"]
# y_pos = np.arange(len(objects)) #
# performance = [10,8,6,4,2,1]
# plt.bar(y_pos, performance, align='center', alpha=0.6)
# plt.xticks(y_pos, objects) # Set the labels for x-axis
# plt.xlabel('Languages')
# plt.ylabel('Usage')
# plt.title('Programming language usage')
# plt.show()

## Horizontal Bar Graph

# objects = ["Python", "C++", "Java", "Perl", "Scala", "Lisp"]
# # y_pos = np.arange(len(objects)) 
# performance = [10,8,6,4,2,1]
# plt.barh(objects, performance, align='center', alpha=0.6, color = 'red')
# plt.yticks(objects)
# plt.xlabel('Usage')
# plt.ylabel('Languages')
# plt.title('Programming language usage')
# plt.show()

## Colored Vertical Bar Graph

# objects = ["Python", "C++", "Java", "Perl", "Scala", "Lisp"]
# colors = ['red', 'green', 'blue', 'yellow', 'cyan', 'magenta']
# y_pos = np.arange(len(objects))
# performance = [10,8,6,4,2,1]
# plt.bar(y_pos, performance, align='center', alpha=0.6, color=colors)
# plt.xticks(y_pos, objects)
# plt.xlabel('Languages')
# plt.ylabel('Usage')
# plt.title('Programming language usage')
# plt.show()

## Bar graph with multiple bars

# x = [1,2,3,4,5,6,7,8,9]
# y = [10,2,3,6,4,9,7,4,2]
# x2 = [1,2,3,4,5,6,7,8,9]
# y2 = [2,4,7,9,5,3,8,10,2]

# plt.bar(x, y, label='Bars1', color='b')
# plt.bar(x2, y2, label='Bars2', color='g')

# plt.legend() # To show labels .. -- Bars1 and Bars2
# plt.title('Bar graph with multiple bars')
# plt.xlabel('Order')
# plt.ylabel('Count')
# plt.show()

## Histogram Plot

# x = [21,22,23,4,5,6,77,8,9,10,31,32,33,34,35,36,65,60,49,50,100]
# num_bins = 10
# plt.hist(x, num_bins, facecolor='green', edgecolor='black', alpha=0.8)
# plt.xlabel('Distribution')
# plt.ylabel('Frequency')
# plt.title('Histogram Plot')
# plt.show()

# Bar Graph – Practice Questions

# 1. Create a bar graph showing the marks of 5 students: [65, 70, 80, 75, 90]. Label both axes.

# students = ['Sameer', 'Kunal', 'Aniket', 'Indrajeet', 'Aditya']
# marks = [65, 70, 80, 75, 90]
# y_axis = [10,20,30,40,50,60,70,80,90,100]
# plt.bar(students, marks, color='blue', alpha=0.7)
# plt.xlabel('Students')
# plt.ylabel('Marks')
# plt.yticks(y_axis) # Show y-axis values from 10 to 100
# plt.title('Marks of 5 Students')
# plt.show()

# 2. Draw a bar graph for sales of products A, B, C, and D with values [150, 200, 180, 220]. Add a title.

# products = ['A', 'B', 'C', 'D']
# sales = [150, 200, 180, 220]
# plt.bar(products, sales, color='orange', alpha=0.7)
# plt.xlabel('Products')
# plt.ylabel('Sales')
# plt.title('Sales of Products')
# plt.show()

# 3. Plot a bar graph representing the population of 5 cities using different colors.

# cities = ['City1', 'City2', 'City3', 'City4', 'City5']
# population = [5, 10, 7, 13, 8] # in thousands
# colors = ['red', 'orange', 'green', 'blue', 'pink']
# y_pos = np.arange(len(cities)) # 
# plt.bar(y_pos, population, align='center', color=colors, alpha=0.7)
# plt.xticks(y_pos, cities)
# plt.xlabel('Cities')
# plt.ylabel('Population (in thousands)')
# plt.title('Population of 5 Cities')
# plt.show()

# Histogram – Practice Questions

# 4. Create a histogram for the data [12, 15, 20, 20, 25, 30, 35, 40, 45, 50] using 5 bins.

# data = [12, 15, 20, 20, 25, 30, 35, 40, 45, 50]
# num_bins = 5
# plt.hist(data, num_bins, facecolor='purple', edgecolor='black', alpha=0.7)
# plt.xlabel('Value Ranges')
# plt.ylabel('Frequency')
# plt.title('Histogram of Given Data')
# plt.show()

# 5. Draw a histogram of student marks between 0 and 100 and add black borders between bars.

# marks = [55, 67, 45, 89, 90, 76, 54, 32, 78, 88, 92, 61, 73, 84, 95]
# num_bins = 10
# plt.hist(marks, num_bins, facecolor='cyan', edgecolor='black', alpha=0.7)
# plt.xlabel('Marks Ranges')
# plt.ylabel('Number of Students')
# plt.title('Histogram of Student Marks')
# plt.show()