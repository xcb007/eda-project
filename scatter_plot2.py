import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/eda.csv")
df["Bowl_Price"] = df["Bowl_Price"].str.replace("$", "").astype(float)

x = df["Soda_Sales"]
y = df["Beer_Sales"]

corr = x.corr(y)
m, b = np.polyfit(x, y, 1)

fig, ax = plt.subplots(figsize=(9, 6))

ax.scatter(x, y, alpha=0.6, edgecolors="steelblue", facecolors="lightblue", linewidths=0.8, zorder=3)

x_line = np.linspace(x.min(), x.max(), 200)
ax.plot(x_line, m * x_line + b, color="tomato", linewidth=1.5, linestyle="--", label=f"Trend line (slope={m:.2f})")

ax.set_xlabel("Soda Sales", fontsize=12)
ax.set_ylabel("Beer Sales", fontsize=12)
ax.set_title("Soda Sales vs Beer Sales", fontsize=14)

# Regression equation box
eq_text = f"Regression Line:\nY = {m:.4f}·X + ({b:.4f})\n\nSlope      = {m:.4f}\nIntercept = {b:.4f}\nPearson r  = {corr:.4f}"
ax.text(0.97, 0.97, eq_text, transform=ax.transAxes, fontsize=9.5,
        verticalalignment="top", horizontalalignment="right",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="lightyellow", edgecolor="gray", alpha=0.9),
        family="monospace")

ax.legend(fontsize=9)
plt.tight_layout()
plt.savefig("data/scatter_beer_vs_soda_annotated.png", dpi=150)
plt.show()
print("Saved to data/scatter_beer_vs_soda_annotated.png")
