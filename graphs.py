import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")
print(df.head())
plt.figure()
sns.scatterplot(x="total_bill", y= "tip", data= df,
    hue="sex",        # color by category
    style="time",     # marker shape
    size="size",      # bubble size
    palette="Set2"    # color theme
    )
plt.title("Scatter Plot")

plt.figure()
sns.histplot(df["total_bill"],bins=20,
    kde=True,
    color="purple")
plt.title("Histogram")

plt.figure()
sns.boxplot(x="day", y="total_bill", data=df, hue="sex",
    palette="coolwarm",
    linewidth=2)
plt.title("Boxplot")

plt.figure()
sns.barplot(x="day", y="total_bill", data=df,  estimator=np.mean,
    ci="sd",
    palette="viridis")
plt.title("Barplot")

plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True,  cmap="coolwarm",
    linewidths=1,
    fmt=".2f")
plt.title("Heatmap")

plt.show()
