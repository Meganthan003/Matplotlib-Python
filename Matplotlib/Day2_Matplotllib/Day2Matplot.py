import numpy as np
import matplotlib.pyplot as plt
x={
    "Days": [1, 2, 3, 4, 5],    
    "Sales": [200, 300, 500, 700, 1100]
}

category={
    "Days": [1, 2, 3, 4, 5],           
    "Sales": [200, 300, 500, 700, 1100]
}

x=np.arange(len(category["Days"]))
width=0.4
plt.bar(x, category["Sales"], width=width, label="Category A", color="orange")
plt.bar(x+width, category["Sales"], width=width, label="Category B", color="blue")
plt.legend()
plt.title("Sales Comparison")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.savefig("sales_comparison.png")
plt.show()

hours=["9AM", "10AM", "11AM", "12PM", "1PM"]
marks=[70, 80, 90, 85, 75]
plt.scatter(hours, marks, color="green", marker="o", s=100)
plt.title("Scatter Plot of Marks vs Hours")
plt.xlabel("Hours")
plt.ylabel("Marks")
plt.savefig("scatter_plot.png")
plt.show()
