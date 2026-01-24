# Start Matplotlib

# Line graph -- simple line graph they show consistent data over time

# Bar Graphs -- used to compare different categories of data

# Histograms Plot -- used to show the distribution of a dataset or bean plots

# Box and Whisker Plots -- used to show the spread and skewness of a dataset

# Box Plot is a standardized way of displaying the distribution of data based on a five-number summary: minimum, first quartile (Q1), median, third quartile (Q3), and maximum.

import numpy as np
import matplotlib.pyplot as plt

# Simple Line Plot

# x = 1,2,3,4,5
# y = 5,10,15,20,25
# plt.plot(x,y) # plt.plot() function is used to plot the points in the graph
# plt.title("Simple Line Plot")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show() # Display the plot

# Computing the x and y coordinates for points on a sine curve

# x = np.arange(0, 3 * np.pi, 0.1)
# y = np.sin(x)
# plt.title("Sine Wave")
# plt.plot(x, y) # Plotting the points using Matplotlib
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()

# Plotting Temperature Variation Over a Week

# x = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
# y = [30,32,34,33,31,29,28]
# plt.plot(x,y)
# plt.title("Temperature Variation Over a Week")
# plt.xlabel("Days")
# plt.ylabel("Temperature")
# plt.show()

# Scatter Plot

# plt.plot([1,2,3,4],[1,4,9,16],'ro') # 'ro' means red color and round points
# plt.title("Scatter Plot Example")
# plt.axis([0,6,0,20]) # axis([xmin,xmax,ymin,ymax])
# plt.show()