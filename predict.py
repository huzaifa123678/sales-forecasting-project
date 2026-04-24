import joblib
import numpy as np

# Load model and scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

input_data = np.array([[ 
    1, 25, 3.5, 1000, 200, 300, 150, 100,
    220, 7, 0, 2012, 5, 20, 1750, 5
]])

# Apply scaling
input_data = scaler.transform(input_data)

prediction = model.predict(input_data)

print("Predicted Sales:", prediction[0])