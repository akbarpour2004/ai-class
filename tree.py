import matplotlib.pyplot as plt
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree

data = {
    "distance": [0.8, 1.2, 4.0, 7.0, 2.0, 8.5],
    "traffic": [0, 0, 1, 0, 1, 1],
    "transport": ["walk", "walk", "metro", "car", "metro", "metro"],
}

df = pd.DataFrame(data)
X = df[["distance", "traffic"]]
y = df["transport"]

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)

plt.figure(figsize=(10, 6))
plot_tree(
    model,
    feature_names=["distance", "traffic"],
    class_names=model.classes_,
    filled=True,
)
plt.show()

pred = model.predict([[3.5, 1]])
print("پیشنهاد:", pred[0])