import pandas as pd
import matplotlib.pyplot as plt

data_set = pd.read_csv("iris.csv")
ax = plt.gca()
colors = ["red", "green", "blue"]
for (sp, subset), color in zip(data_set.groupby("class"), colors):
    subset.plot(kind = "scatter", x="sepal length", y="sepal width",label=sp, color=color, alpha=0.7, ax = ax)
plt.title("Sepal Length vs Width of Iris Species")
plt.savefig("Sepal_ScatterPlot.png")
plt.close()

fig, axes = plt.subplots(1, 3, figsize=(18, 6), sharex=True, sharey=True)
for i, (sp, subset) in enumerate(data_set.groupby("class")):
    ax = axes[i]
    ax.scatter(subset["petal length"], subset["petal width"],
               color=colors[i], label=sp, alpha=0.7)
    ax.set_title(f"Petal Length vs Width of {sp}")
    ax.set_xlabel("Petal Length")
    ax.set_ylabel("Petal Width")
    ax.legend()
plt.tight_layout()
plt.savefig("Petal_subPlots.png")
plt.close()
