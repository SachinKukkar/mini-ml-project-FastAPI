import numpy as np
from sklearn.linear_model import LinearRegression
import joblib

# Training data
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
y = np.array([2, 4, 6, 8, 10, 12, 14, 16])

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "model.joblib")
print("Model trained and saved as model.joblib")
