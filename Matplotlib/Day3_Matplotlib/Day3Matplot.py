import numpy as np
import matplotlib.pyplot as plt

x=np.random.rand(50)
y=np.random.rand(50)
colors=np.random.rand(50)
sizes=np.random.randint(20,200,50)
plt.scatter(x,y,c=colors,s=sizes,alpha=0.6)
plt.title("colourful scatter plot")
plt.savefig("scatter_plot.png")
plt.show()

#pie chart
labels=["rand","transport","food","savings","other"]
expenses=[30,20,50,35,40]
plt.pie(expenses,labels=labels,autopct="%1.1f%%",startangle=90,colors=["orange","blue","green","red","purple"])
plt.savefig("piechart.png")
plt.show()

print(plt.style.available)
