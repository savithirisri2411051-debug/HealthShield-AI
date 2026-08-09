import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

print("Training models...")

os.makedirs("models", exist_ok=True)

# ================= HEART =================
heart = pd.read_csv("data/heart.csv")

# Use only simple features
heart = heart[['age','trestbps','chol','thalach','target']]

Xh = heart.drop('target', axis=1)
yh = heart['target']

heart_model = RandomForestClassifier()
heart_model.fit(Xh, yh)

pickle.dump(heart_model, open("models/heart.pkl", "wb"))
print("✔ Heart model saved")

# ================= DIABETES =================
diabetes = pd.read_csv("data/diabetes.csv")

Xd = diabetes.drop("Outcome", axis=1)
yd = diabetes["Outcome"]

diabetes_model = RandomForestClassifier()
diabetes_model.fit(Xd, yd)

pickle.dump(diabetes_model, open("models/diabetes.pkl", "wb"))
print("✔ Diabetes model saved")

# ================= KIDNEY (SIMPLIFIED) =================
kidney = pd.read_csv("data/kidney_disease.csv")

kidney.replace('?', pd.NA, inplace=True)
kidney = kidney.dropna()

# convert numeric columns
for col in kidney.columns:
    kidney[col] = pd.to_numeric(kidney[col], errors='ignore')

# use only stable numeric features
kidney = kidney[['age','bp','bgr','bu','sc','classification']]

kidney['classification'] = kidney['classification'].map({'ckd':1, 'notckd':0})

Xk = kidney.drop('classification', axis=1)
yk = kidney['classification']

kidney_model = RandomForestClassifier()
kidney_model.fit(Xk, yk)

pickle.dump(kidney_model, open("models/kidney.pkl", "wb"))
print("✔ Kidney model saved")

print("All models trained successfully!")