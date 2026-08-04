from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.utils import resample

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "ai4i2020 copy.csv"
BALANCED_DATA_PATH = BASE_DIR / "balanced_ai4i2020.csv"
MODEL_PATH = BASE_DIR / "model.pkl"

FEATURE_COLUMNS = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]
TARGET_COLUMN = "Machine failure"


df = pd.read_csv(DATA_PATH)

df_majority = df[df[TARGET_COLUMN] == 0]
df_minority = df[df[TARGET_COLUMN] == 1]

print("Before balancing:")
print(df[TARGET_COLUMN].value_counts())

target_size = min(len(df_majority), 5000)
df_minority_upsampled = resample(
    df_minority,
    replace=True,
    n_samples=target_size,
    random_state=42,
)
df_majority_downsampled = resample(
    df_majority,
    replace=False,
    n_samples=target_size,
    random_state=42,
)
df_balanced = pd.concat([df_majority_downsampled, df_minority_upsampled])
df_balanced = df_balanced.sample(frac=1, random_state=42)

print("\nAfter balancing:")
print(df_balanced[TARGET_COLUMN].value_counts())

df_balanced.to_csv(BALANCED_DATA_PATH, index=False)

X = df_balanced[FEATURE_COLUMNS]
y = df_balanced[TARGET_COLUMN]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.4f}")

joblib.dump(model, MODEL_PATH)
print(f"Model saved successfully at {MODEL_PATH}")
