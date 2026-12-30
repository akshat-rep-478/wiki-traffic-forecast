import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/views.csv", parse_dates=["date"])

fig, axes = plt.subplots(2, 4, figsize=(16, 6), sharex=True)
for ax, (name, g) in zip(axes.flat, df.groupby("article")):
    ax.plot(g["date"], g["views"])
    ax.set_yscale("log")
    ax.set_title(name, fontsize=9)
    ax.tick_params(labelsize=7)
plt.tight_layout()
import os
os.makedirs("images", exist_ok=True)
plt.savefig("images/all_articles.png", dpi=120)
plt.show()