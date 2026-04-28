import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/eda.csv")
df["Bowl_Price"] = df["Bowl_Price"].str.replace("$", "").astype(float)

fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(df["Soda_Sales"], df["Beer_Sales"], alpha=0.6, edgecolors="steelblue", facecolors="lightblue", linewidths=0.8)

ax.set_xlabel("Soda Sales", fontsize=12)
ax.set_ylabel("Beer Sales", fontsize=12)
ax.set_title("Soda Sales vs Beer Sales", fontsize=14)

corr = df["Soda_Sales"].corr(df["Beer_Sales"])
ax.annotate(f"r = {corr:.2f}", xy=(0.05, 0.93), xycoords="axes fraction", fontsize=11, color="dimgray")

plt.tight_layout()
plt.savefig("data/scatter_soda_vs_beer.png", dpi=150)
plt.show()
print("Saved to data/scatter_soda_vs_beer.png")
