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
plt.show()