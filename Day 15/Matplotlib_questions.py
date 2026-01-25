# Matplotlib Practice Questions

import matplotlib.pyplot as plt
import numpy as np

# 1. Write a Python program to plot a line chart showing temperature changes over 7 days.

# x = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
# y = [30,32,34,33,31,29,28]
# plt.plot(x,y, color='orange', marker='o')
# plt.title("Temperature Variation Over a Week")
# plt.xlabel("Days")
# plt.ylabel("Temperature")
# plt.show()

# Create a simple line plot of y = 2x + 1 for x values ranging from 0 to 10.

# x = np.arange(0, 11)
# y = 2 * x + 1
# plt.figure()
# plt.plot(x, y, label='y = 2x + 1')
# plt.title('Line Plot of y = 2x + 1')
# plt.xlabel('x values')
# plt.ylabel('y values')
# plt.legend()
# plt.grid()
# plt.show()

# Create a scatter plot of random data points.

# np.random.seed(0)
# x = np.random.rand(15)
# y = np.random.rand(15)
# plt.figure()
# plt.scatter(x, y, color='blue', marker='o')
# plt.title('Scatter Plot of Random Data Points')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.grid()
# plt.show()

# Create a bar chart showing the population of 5 different countries.

# countries = ['A', 'B', 'C', 'D', 'E']
# population = [50, 80, 30, 70, 85]
# plt.figure()
# plt.bar(countries, population, color='red')
# plt.title('Population of Different Countries')
# plt.xlabel('Countries')
# plt.ylabel('Population (in millions)')
# plt.show()

# Create a histogram of 1000 random numbers drawn from a normal distribution.

# data = np.random.randn(1000)
# plt.figure()
# plt.hist(data, bins=30, color='green', alpha=0.8, edgecolor='black')
# plt.title('Histogram of Random Numbers from Normal Distribution')
# plt.xlabel('Value')
# plt.ylabel('Frequency')
# plt.show()