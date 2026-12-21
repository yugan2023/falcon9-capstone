import matplotlib

matplotlib.use("Agg")
import pandas as pd, numpy as np, seaborn as sns, matplotlib.pyplot as plt

np.random.seed(7)
d = pd.read_csv("dataset_part_2.csv")
for var, name in [("FlightNumber", "flightorbit"), ("PayloadMass", "massorbit")]:
    f, ax = plt.subplots(figsize=(12, 4.2))
    sns.stripplot(
        x=var,
        y="Orbit",
        hue="Class",
        data=d,
        palette={1: "#006ABC", 0: "#D35500"},
        orient="h",
        jitter=0.17,
        size=8,
        legend=False,
        linewidth=0.5,
        edgecolor="white",
    )
    ax.xaxis.grid(color="#dddddd")
    ax.set_axisbelow(True)
    ax.set_xlabel(
        "Flight number" if var == "FlightNumber" else "Payload mass (kg)", fontsize=14
    )
    ax.tick_params(labelsize=12)
    ax.set_ylabel("")
    sns.despine()
    plt.tight_layout()
    plt.savefig(name + ".png", dpi=145)
    plt.close()
