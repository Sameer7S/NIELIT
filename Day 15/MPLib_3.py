import matplotlib.pyplot as plt

## pie chart

labels = ['Python', 'C++', 'Ruby', 'Java']
sizes = [215, 130, 245, 210]
colors = ['gold', 'yellowgreen', 'lightcoral', 'lightskyblue']
explode = (0.1, 0, 0, 0)  # explode 1st slice  
plt.pie(sizes, explode=explode, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=280)
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.title("Programming Language Usage")
plt.show()