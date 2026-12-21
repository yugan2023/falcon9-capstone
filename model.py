import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix

d = pd.read_csv("dataset_part_2.csv")
X = pd.read_csv("dataset_part_3.csv")
y = d.Class
x, t, a, b = train_test_split(X, y, test_size=0.2, random_state=2)
models = [
    (
        LogisticRegression(max_iter=1500, solver="liblinear"),
        dict(C=[0.01, 0.1, 1], penalty=["l1", "l2"]),
    ),
    (
        SVC(),
        dict(
            kernel=["linear", "rbf", "poly", "sigmoid"],
            C=np.logspace(-3, 3, 5),
            gamma=np.logspace(-3, 3, 5),
        ),
    ),
    (
        DecisionTreeClassifier(random_state=42),
        dict(
            criterion=["gini", "entropy"],
            max_depth=[2, 3, 4, 5, 8, 12, None],
            min_samples_leaf=[1, 2, 4],
            max_features=[None, "sqrt"],
        ),
    ),
    (
        KNeighborsClassifier(),
        dict(n_neighbors=list(range(1, 11)), p=[1, 2], weights=["uniform", "distance"]),
    ),
]
scores = []
matrices = []
for m, g in models:
    p = make_pipeline(StandardScaler(), m)
    prefix = p.steps[-1][0] + "__"
    r = GridSearchCV(p, {prefix + k: v for k, v in g.items()}, cv=10).fit(x, a)
    print(
        m,
        r.best_score_,
        r.score(t, b),
        confusion_matrix(b, r.predict(t)),
        r.best_params_,
        flush=True,
    )
    scores.append((r.best_score_, r.score(t, b)))
    matrices.append(confusion_matrix(b, r.predict(t)))
import matplotlib.pyplot as plt
import seaborn as sns

df = (
    pd.DataFrame(
        scores,
        index=["Logistic regression", "SVM", "Decision tree", "KNN"],
        columns=["10-fold validation", "Test set"],
    )
    * 100
)
ax = df.plot.bar(
    rot=0,
    color=["#133B68", "#EC801E"],
    figsize=(11, 4),
    ylim=(0, 110),
    ylabel="Accuracy (%)",
)
for bars in ax.containers:
    ax.bar_label(bars, fmt="%.2f%%")
ax.legend(loc="lower center", ncol=2)
plt.tight_layout()
plt.savefig("accuracy.png")
plt.close()
sns.heatmap(
    matrices[0],
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Class 0", "Class 1"],
    yticklabels=["Class 0", "Class 1"],
)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.savefig("confusion.png")
