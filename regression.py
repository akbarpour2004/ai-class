import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "minutes": [15, 30, 45, 60, 75, 90],
    "calories": [95, 190, 290, 385, 480, 575],
}

df = pd.DataFrame(data)
X = df[["minutes"]]
y = df["calories"]

model = LinearRegression()
model.fit(X, y)

y_line = model.predict(X)
pred_50 = model.predict([[50]])[0]
print(f"کالری تخمینی برای ۵۰ دقیقه: {pred_50:.1f}")

plt.scatter(X, y, color="blue", label="Actual Data")
plt.plot(X, y_line, color="red", label="Linear Regression Line")
plt.xlabel("Minutes")
plt.ylabel("Calories")
plt.legend()
plt.show()