import matplotlib.pyplot as plt
import pandas as pd

x=[1, 2, 3, 4, 5]
y=[2, 3, 5, 7, 11]
plt.plot(x,y)
plt.show()

a={
    "Days": [1, 2, 3, 4, 5],
    "Sales": [200, 300, 500, 700, 1100]
}

df=pd.DataFrame(a)
plt.plot(df["Days"], df["Sales"])
plt.savefig("sales_plot.png")
plt.show()

x=[22, 44, 55, 66, 77]
y1=[11, 22, 33, 44, 55]
y2=[10, 20, 30, 40, 50]
plt.plot(x, y,color="red", linewidth=5, linestyle="--", marker="o", markersize=10, markerfacecolor="blue", markeredgewidth=3, markeredgecolor="green")
plt.savefig("custom_plot.png")
plt.show()

plt.plot(x,y,"go--")
plt.savefig("scatter_plot.png")
plt.show()

plt.plot(x,y1,"ro--",label="y1",color='blue',marker='o',linestyle='--',linewidth=2,markersize=10)
plt.plot(x,y2,"go--",label="y2",color='green',marker='s',linestyle='--',linewidth=2,markersize=10)
plt.xlabel("Months")
plt.ylabel("Items Sold")
plt.grid(True)
plt.savefig("line_plot.png")
plt.show()

fig,axis=plt.subplots(1,2)
axis[0].plot(x,y1,color='blue')
axis[1].plot(x,y2,color='orange')
axis[0].set_title("Graph 1")
axis[1].set_title("graph 2")
plt.savefig("subplots.png")
plt.show()

x=[1, 2, 3, 4, 5]
y1=[2, 3, 5, 7, 11]
y2=[1, 4, 6, 8, 10]
fig,axis=plt.subplots(2,2,figsize=(8,6))
axis[0,0].plot(x,y1)
axis[0,0].set_title("Top left")
axis[0,1].bar(x,y2)
axis[0,1].set_title("Top right")
axis[1,0].hist(x,y1)
axis[1,0].set_title("Bottom left")
axis[1,1].scatter(x,y2)
axis[1,1].set_title("Bottom right")
plt.tight_layout()  
plt.savefig("multiple_subplots.png")
plt.show()

subjects=["Maths","Physics","Chemistry","Biology","English"]
marks=[90,80,70,60,50]
colors=["red","blue","green","orange","purple"]
plt.bar(subjects,marks,color=colors)
plt.title("Bar Graph")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.savefig("bar_graph.png")
plt.show()