import matplotlib.pyplot as plt
import pandas as pd

x=[1, 2, 3, 4, 5]
y=[2, 3, 5, 7, 11]
plt.plot(x,y)
plt.title("My First Graph")
plt.savefig("mygraph.png")
plt.show()

a={
    "Days": [1, 2, 3, 4, 5],
    "Sales": [200, 300, 500, 700, 1100]
}

df=pd.DataFrame(a)
plt.plot(df["Days"], df["Sales"])
plt.savefig("mygraph2.png")
plt.show()

x=[22, 44, 55, 66, 77]
y1=[11, 22, 33, 44, 55]
y2=[10, 20, 30, 40, 50]
plt.plot(x, y,color="red", linewidth=5, linestyle="--", marker="o", markersize=10, markerfacecolor="blue", markeredgewidth=3, markeredgecolor="green")
plt.savefig("mygraph3.png")
plt.show()

plt.plot(x,y,"go--")
plt.savefig("mygraph4.png")
plt.show()

plt.plot(x,y1,"ro--",label="y1",color='blue',marker='o',linestyle='--',linewidth=2,markersize=10)
plt.plot(x,y2,"go--",label="y2",color='green',marker='s',linestyle='--',linewidth=2,markersize=10)
plt.xlabel("Months")
plt.ylabel("Items Sold")
plt.grid(True)  
plt.savefig("mygraph5.png")
plt.show() 