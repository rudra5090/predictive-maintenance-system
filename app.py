from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, render_template, request

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"
FEATURE_COLUMNS = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]

app = Flask(__name__)
model = joblib.load(MODEL_PATH)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    prediction = None
    error = None

    if request.method == 'POST':
        try:
            features = pd.DataFrame([{
                "Air temperature [K]": float(request.form['air_temp']),
                "Process temperature [K]": float(request.form['process_temp']),
                "Rotational speed [rpm]": float(request.form['speed']),
                "Torque [Nm]": float(request.form['torque']),
                "Tool wear [min]": float(request.form['wear']),
            }], columns=FEATURE_COLUMNS)

            result = model.predict(features)[0]
            prediction = (
                "Machine Failure Detected"
                if result == 1
                else "Machine Health Normal"
            )
        except (KeyError, ValueError):
            error = "Please enter valid numeric values for all fields."

    return render_template('result.html', prediction=prediction, error=error)

if __name__ == '__main__':
    app.run(debug=True, port=5016)
