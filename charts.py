import pandas as pd, numpy as np, matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns

d = pd.read_csv("dataset_part_2.csv")
navy = "#133B68"
blue = "#006ABD"
orange = "#D35500"
p = {0: orange, 1: blue}
sns.set_theme(
    style="whitegrid",
    font_scale=1.24,
    rc={
        "text.color": navy,
        "axes.labelcolor": navy,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
    },
)


def save(n):
    plt.tight_layout(pad=0.55)
    plt.savefig(str(n) + ".png", dpi=145, bbox_inches="tight", facecolor="white")
    plt.close()


for x, n in [("FlightNumber", 6), ("PayloadMass", 7)]:
    f, ax = plt.subplots(figsize=(12, 4))
    sns.stripplot(
        data=d,
        x=x,
        y="LaunchSite",
        hue="Class",
        palette=p,
        orient="h",
        jitter=0.23,
        size=9,
        ax=ax,
        linewidth=0.5,
        edgecolor="white",
        legend=False,
    )
    ax.set(ylabel="", xlabel="Flight number" if n == 6 else "Payload mass (kg)")
    ax.xaxis.grid()
    save(n)
f, ax = plt.subplots(figsize=(12, 4.15))
z = (
    d.groupby("Orbit")
    .Class.agg(["sum", "size", "mean"])
    .sort_values("mean", ascending=False)
)
a = ax.bar(
    z.index, z["mean"] * 100, color=[orange if k == 1 else blue for k in z["size"]]
)
ax.bar_label(
    a, labels=[f"{r['sum']:.0f}/{r['size']:.0f}" for k, r in z.iterrows()], padding=4
)
ax.set(ylabel="Positive landings (%)", ylim=(0, 120), yticks=range(0, 101, 25))
save(8)
f, ax = plt.subplots(figsize=(12, 4.1))
z = d.groupby(d.Date.str[:4].astype(int)).Class.mean() * 100
ax.plot(z.index, z.values, "o-", color=blue, lw=3, ms=10)
ax.set(ylim=(-5, 110), xticks=z.index, ylabel="Positive landings (%)")
[ax.text(x, y + 6, f"{y:.0f}%", ha="center") for x, y in z.items()]
save(9)
